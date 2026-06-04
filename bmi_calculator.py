"""
BMI 计算器
根据身高（米）和体重（公斤）计算身体质量指数（BMI），并判断健康等级。
"""


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    计算 BMI 值。

    公式：BMI = 体重(kg) / 身高(m)²
    """
    return weight_kg / (height_m ** 2)


def get_bmi_category(bmi: float) -> str:
    """
    根据 BMI 值判断身体质量等级。

    分级标准（中国常用参考）：
    - BMI < 18.5：偏瘦
    - 18.5 <= BMI < 24：正常
    - 24 <= BMI < 28：超重
    - BMI >= 28：肥胖
    """
    if bmi < 18.5:
        return "偏瘦"
    if bmi < 24:
        return "正常"
    if bmi < 28:
        return "超重"
    return "肥胖"


def read_positive_float(prompt: str) -> float:
    """
    读取大于 0 的浮点数；输入字母、负数或零时提示重新输入。
    """
    while True:
        user_input = input(prompt)
        try:
            value = float(user_input)
        except ValueError:
            print("输入无效，请输入数字，请重新输入。")
            continue
        if value <= 0:
            print("请输入大于 0 的数值，请重新输入。")
            continue
        return value


def main() -> None:
    """主程序：获取用户输入，输出 BMI 结果及等级判断。"""
    # 1. 用户输入身高（米），非法输入时重新输入
    height_m = read_positive_float("请输入您的身高（米）：")

    # 2. 用户输入体重（公斤），非法输入时重新输入
    weight_kg = read_positive_float("请输入您的体重（公斤）：")

    # 3. 计算 BMI：体重 ÷ 身高的平方
    bmi = calculate_bmi(weight_kg, height_m)

    # 4. 根据 BMI 判断等级
    category = get_bmi_category(bmi)

    # 5. 输出 BMI 结果（保留两位小数）及等级
    print(f"您的 BMI 为：{bmi:.2f}")
    print(f"身体质量等级：{category}")


if __name__ == "__main__":
    main()