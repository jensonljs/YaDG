#include <iostream>
int main() {
	std::cout << "YaDG 数据生成器（Yet another Data Generator）一键安装 Copyright (c) 2027 jensonljs.\n";
	std::cout << "检查 Python 环境……\n";
	if (std::system("py -V")) {
		std::cout << "未检测到 Python 环境。请到官网 https://www.python.org/downloads/ 自行安装，安装完成后重新运行此程序。\n";
		std::cout << "安装时请勾选 \"Add python.exe to PATH\"，其它选项不变。\n";
		return 0;
	}
	std::cout << "Python 环境检测成功。\n";
	std::cout << "检查 CYaRon 库……\n";
	if (std::system("py -c \"import cyaron\" >nul 2>nul")) {
		std::cout << "第一次检验失败，正在尝试使用 pip 安装 CYaRon 库……\n";
		if (std::system("py -m pip install cyaron")) {
			std::cout << "安装失败，请检查网络环境后重试。\n";
			return 0;
		}
		std::cout << "安装成功。\n";
	} else {
		std::cout << "CYaRon 库检测成功。\n";
	}
	std::cout << "检查 xeger.py……\n";
	std::system("py patch.py");
	if (std::system("py -c \"import cyaron\" >nul 2>nul")) {
		std::cout << "第二次检验失败，请排查错误后重试。\n";
		return 0;
	}
	std::cout << "xeger.py 检测成功。\n";
	std::cout << "尝试启动主程序……\n";
	if (std::system("py YaDG.py")) {
		std::cout << "启动失败。请检查您的 Python 是否安装 tkinter，版本是否太旧，或库是否太旧。\n";
	} else {
		std::cout << "启动成功。\n";
	}
	std::system("pause");
	return 0;
}