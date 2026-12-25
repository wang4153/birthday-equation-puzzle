# Birthday Equation Puzzle

将生日编码为二元二次方程组的谜题生成器（Python + Tkinter GUI）。

## 功能

输入月份和日期，生成一组展开后的二元二次方程组，其唯一解就是对应的生日：

- 第一条方程：`xy - D·x - M·y + M·D = 0`
- 第二条方程：`k·x² - 2kM·x - y + kM² + D = 0`

程序会随机选择非零系数 `k`，并隐藏原始因式结构。

## 运行

需要 Python 3.9+（仅使用标准库）：

```bash
python birthday_equation.py