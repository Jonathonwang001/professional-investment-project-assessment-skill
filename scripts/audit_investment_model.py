#!/usr/bin/env python3
"""Audit a finance/investment workbook without modifying it.
Usage: python audit_investment_model.py <workbook.xlsx> [--output audit.md]
"""
import argparse
from pathlib import Path
from openpyxl import load_workbook

ERROR_PREFIXES = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!")


def is_formula(v):
    return isinstance(v, str) and v.startswith("=")


def is_number_input(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("workbook", type=Path)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    output = args.output or args.workbook.with_name(args.workbook.stem + "_model_audit.md")

    wb_formula = load_workbook(args.workbook, data_only=False, keep_links=True)
    wb_values = load_workbook(args.workbook, data_only=True, keep_links=True)
    formula_count = 0
    error_cells, input_without_comment = [], []
    formula_by_sheet = {}

    for ws in wb_formula.worksheets:
        count = 0
        vw = wb_values[ws.title]
        for row in ws.iter_rows():
            for cell in row:
                if is_formula(cell.value):
                    count += 1
                    formula_count += 1
                    cached = vw[cell.coordinate].value
                    if isinstance(cached, str) and cached.startswith(ERROR_PREFIXES):
                        error_cells.append(f"{ws.title}!{cell.coordinate} = {cached}")
                elif is_number_input(cell.value) and cell.row >= 8 and cell.comment is None:
                    # Candidate only: structural numeric labels are not necessarily model inputs.
                    input_without_comment.append(f"{ws.title}!{cell.coordinate} = {cell.value}")
        formula_by_sheet[ws.title] = count

    lines = [
        f"# 模型审计：{args.workbook.name}",
        "",
        f"- 工作表数：{len(wb_formula.sheetnames)}",
        f"- 公式总数：{formula_count}",
        f"- 错误缓存数：{len(error_cells)}",
        f"- 无来源评论的数值候选数：{len(input_without_comment)}",
        "",
        "## 公式分布",
        "",
        "| 工作表 | 公式数 |",
        "|---|---:|",
    ]
    lines += [f"| {name} | {count} |" for name, count in formula_by_sheet.items()]
    lines += ["", "## 错误缓存", ""]
    lines += error_cells or ["未发现错误缓存值。"]
    lines += ["", "## 无来源评论的数值候选（需人工区分为输入、行号或结构数值）", ""]
    lines += input_without_comment[:200] or ["未发现候选项。"]
    lines += ["", "## 使用说明", "", "本脚本不修改工作簿。运行前应使用Excel或LibreOffice重算；审计结果中的无评论数值为候选项，必须人工判断是否属于硬编码模型输入。"]
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(output)
    if error_cells:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
