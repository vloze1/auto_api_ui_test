import os
import sys
import argparse
import subprocess
from datetime import datetime

class TestRunner:
    """测试运行器，提供命令行执行测试的功能"""
    
    def __init__(self):
        """初始化测试运行器"""
        # 项目根目录
        self.project_root = os.path.dirname(os.path.abspath(__file__))
        # 测试报告目录
        self.reports_dir = os.path.join(self.project_root, "reports")
        self.allure_results_dir = os.path.join(self.reports_dir, "allure-results")
        self.allure_report_dir = os.path.join(self.reports_dir, "allure-report")
    
    def parse_args(self):
        """
        解析命令行参数
        :return: 参数对象
        """
        parser = argparse.ArgumentParser(description="接口自动化测试运行器")
        
        # 添加命令行参数
        parser.add_argument(
            "--env", 
            choices=["dev", "test", "prod"], 
            default="dev", 
            help="指定测试环境 (默认: dev)"
        )
        
        parser.add_argument(
            "--test-case", 
            help="指定要运行的测试用例文件或目录"
        )
        
        parser.add_argument(
            "--marker", 
            help="指定要运行的测试标记，如 -m smoke"
        )
        
        parser.add_argument(
            "--clean", 
            action="store_true", 
            help="清理之前的测试报告"
        )
        
        parser.add_argument(
            "--generate-report", 
            action="store_true", 
            help="生成allure测试报告"
        )
        
        parser.add_argument(
            "--open-report", 
            action="store_true", 
            help="生成报告后自动打开"
        )
        
        return parser.parse_args()
    
    def clean_reports(self):
        """
        清理之前的测试报告
        """
        if os.path.exists(self.allure_results_dir):
            print(f"清理测试结果目录: {self.allure_results_dir}")
            for file in os.listdir(self.allure_results_dir):
                file_path = os.path.join(self.allure_results_dir, file)
                if os.path.isfile(file_path):
                    os.remove(file_path)
        
        if os.path.exists(self.allure_report_dir):
            print(f"清理测试报告目录: {self.allure_report_dir}")
            for root, dirs, files in os.walk(self.allure_report_dir, topdown=False):
                for file in files:
                    os.remove(os.path.join(root, file))
                for dir in dirs:
                    os.rmdir(os.path.join(root, dir))
    
    def run_tests(self, args):
        """
        执行测试用例
        :param args: 命令行参数
        :return: 测试执行结果
        """
        # 构建pytest命令
        pytest_cmd = [
            "pytest",
            f"--alluredir={self.allure_results_dir}",
            f"--env={args.env}"
        ]
        
        # 添加测试用例参数
        if args.test_case:
            pytest_cmd.append(args.test_case)
        else:
            # 默认运行testcases目录下的所有测试用例
            pytest_cmd.append(os.path.join(self.project_root, "testcases"))
        
        # 添加标记参数
        if args.marker:
            pytest_cmd.extend(["-m", args.marker])
        
        # 添加详细日志
        pytest_cmd.append("-v")
        
        print(f"执行测试命令: {' '.join(pytest_cmd)}")
        
        # 执行pytest命令
        try:
            result = subprocess.run(
                pytest_cmd,
                check=True,
                capture_output=True,
                text=True
            )
            print("测试执行成功！")
            print(result.stdout)
            return 0
        except subprocess.CalledProcessError as e:
            print(f"测试执行失败: {e}")
            print(e.stdout)
            print(e.stderr)
            return e.returncode
    
    def generate_allure_report(self):
        """
        生成allure测试报告
        """
        # 检查allure命令是否可用
        try:
            subprocess.run(["allure", "--version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("错误: 未找到allure命令，请先安装allure")
            return False
        
        # 生成报告命令
        generate_cmd = [
            "allure", 
            "generate", 
            self.allure_results_dir,
            "-o", 
            self.allure_report_dir,
            "--clean"
        ]
        
        print(f"生成测试报告命令: {' '.join(generate_cmd)}")
        
        try:
            subprocess.run(generate_cmd, check=True)
            print(f"测试报告已生成: {self.allure_report_dir}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"生成测试报告失败: {e}")
            return False
    
    def open_allure_report(self):
        """
        打开allure测试报告
        """
        # 打开报告命令
        open_cmd = ["allure", "open", self.allure_report_dir]
        
        print(f"打开测试报告命令: {' '.join(open_cmd)}")
        
        try:
            subprocess.Popen(open_cmd)
            print("测试报告已在浏览器中打开")
            return True
        except Exception as e:
            print(f"打开测试报告失败: {e}")
            return False
    
    def run(self):
        """
        运行测试的主入口
        """
        # 解析命令行参数
        args = self.parse_args()
        
        print(f"开始执行接口自动化测试 - 环境: {args.env}")
        print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # 确保报告目录存在
        os.makedirs(self.reports_dir, exist_ok=True)
        os.makedirs(self.allure_results_dir, exist_ok=True)
        
        # 清理之前的报告
        if args.clean:
            self.clean_reports()
        
        # 执行测试
        test_result = self.run_tests(args)
        
        # 生成报告
        if args.generate_report or args.open_report:
            report_generated = self.generate_allure_report()
            
            # 打开报告
            if args.open_report and report_generated:
                self.open_allure_report()
        
        print(f"测试执行完成 - 结果: {'成功' if test_result == 0 else '失败'}")
        return test_result

if __name__ == "__main__":
    """主程序入口"""
    runner = TestRunner()
    sys.exit(runner.run())