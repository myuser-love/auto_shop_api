import pytest
import os

if __name__ == "__main__":
    # 报告保存路径
    report_path = "./report/order_test_report.html"
    # pytest执行参数
    # ./test_case 指定执行目录 -v详细打印 --html生成报告
    pytest.main([
        "./test_case/",
        "-v",
        "-s",
        f"--html={report_path}"
    ])
    # 打印报告绝对路径，方便打开
    print(f"自动化执行完成，报告路径：{os.path.abspath(report_path)}")