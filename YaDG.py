import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from random import randint
import os, string, subprocess, sys
from cyaron import String, Vector, Graph, Edge

gen_types = ["请选择", "数字（高精度）", "数列", "字符（串）", "图"]
string_types = ["仅小写字母", "仅大写字母", "字母", "字母和数字", "可见字符"]
num_types = ["正", "负", "正负"]

class DataGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("YaDG 数据生成器")
        self.root.geometry("1200x800")
        self.root.config(bg="#f0f0f0")
        self.root.iconbitmap(os.path.join(getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__))), "YaDG.ico"))
        
        self.params = {}
        self.input_params = {}
        self.output_params = {}
        self.settings = {
            "style" : tk.StringVar(value="modern")
        }
        self.entries = {}
        
        menu = tk.Menu(self.root)
        self.root.config(menu=menu)
        
        settings_menu = tk.Menu(menu, tearoff=0)
        
        style_menu = tk.Menu(settings_menu, tearoff=0)
        style_menu.add_radiobutton(label="经典样式（Classic tk）", value="classic", variable=self.settings["style"], command=self.build_ui)
        style_menu.add_radiobutton(label="现代样式（Modern ttk）", value="modern", variable=self.settings["style"], command=self.build_ui)
        settings_menu.add_cascade(label="界面样式", menu=style_menu)
        
        menu.add_cascade(label="设置", menu=settings_menu)
        
        about_menu = tk.Menu(menu, tearoff=0)
        about_menu.add_command(label="关于 YaDG 数据生成器", command=self.show_about)
        
        menu.add_cascade(label="关于", menu=about_menu)
        
        self.paned = tk.PanedWindow(self.root, orient=tk.HORIZONTAL, sashrelief=tk.FLAT, sashwidth=2, bg="#cccccc")
        self.paned.pack(fill="both", expand=True)
        
        self.left=tk.Frame(self.paned, bg="#f0f0f0")
        self.right=tk.Frame(self.paned, bg="#f0f0f0")
        
        self.paned.add(self.left, minsize=700)
        self.paned.add(self.right, minsize=300)
        
        self.input_frame = ttk.Labelframe(self.left, text="输入数据生成配置", padding=10)
        self.input_frame.pack(fill="x", padx=20, pady=10)
        
        self.var_type = tk.StringVar(value="请选择")
        
        self.output_frame = ttk.Labelframe(self.left, text="输出数据生成配置", padding=10)
        self.output_frame.pack(fill="x", padx=20, pady=10)
        
        self.generate_frame = ttk.Labelframe(self.left, text="生成操作", padding=10)
        self.generate_frame.pack(fill="x", padx=20, pady=10)
        
        self.params_frame = ttk.Labelframe(self.left, text="参数配置", padding=10)
        
        self.build_ui()
        
        self.input_data_view = tk.Text(self.right)
        self.input_data_view.insert(tk.INSERT, "输入数据预览")
        self.input_data_view.config(state=tk.DISABLED)
        self.input_data_view.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.output_data_view = tk.Text(self.right)
        self.output_data_view.insert(tk.INSERT, "输出数据预览")
        self.output_data_view.config(state=tk.DISABLED)
        self.output_data_view.pack(fill="both", expand=True, padx=20, pady=10)
    
    def build_ui(self):
        style = self.settings["style"].get()
        if style == "classic":
            self.paned.config(sashrelief=tk.SUNKEN, sashwidth=6, bg="#c0c0c0")
        else:
            self.paned.config(sashrelief=tk.FLAT, sashwidth=2, bg="#cccccc")
        
        self.clear_widgets(self.input_frame)
        self.add_entry(self.input_frame, 0, 0, "生成输入文件名:", "data", self.input_params)

        tk.Label(self.input_frame, text="数据类型：").grid(row=2, column=0, sticky=tk.W, pady=10)

        type_combo = ttk.Combobox(self.input_frame, values=gen_types, textvariable=self.var_type, state="readonly", width=15)
        type_combo.grid(row=2, column=1, sticky=tk.W, pady=10)
        type_combo.bind("<<ComboboxSelected>>", self.change_type)
        
        self.clear_widgets(self.output_frame)
        self.add_entry(self.output_frame, 0, 0, "生成输出文件名:", "data", self.output_params)
        self.add_entry(self.output_frame, 1, 0, "标程可执行文件路径:", "./std.exe", self.output_params)
        self.add_entry(self.output_frame, 2, 0, "运行超时时间（秒）:", "5", self.output_params)
        
        exe_path_choose_button = self.add_button(self.output_frame, text="选择文件", command=self.choose_exe)
        exe_path_choose_button.grid(row=2, column=2, sticky=tk.W, padx=10)
        
        self.clear_widgets(self.generate_frame)
        generate_button1 = self.add_button(self.generate_frame, text="生成一组输入数据", command=self.generate_input_data_once)
        generate_button1.grid(row=0, column=0, sticky=tk.W, pady=10)
        
        generate_button2 = self.add_button(self.generate_frame, text="保存输入文件", command=self.save_input_file)
        generate_button2.grid(row=0, column=1, sticky=tk.W, padx=20, pady=10)
        
        generate_button3 = self.add_button(self.generate_frame, text="复制输入数据至剪贴板", command=self.copy_input_data)
        generate_button3.grid(row=0, column=2, sticky=tk.W, padx=20, pady=10)
        
        generate_button4 = self.add_button(self.generate_frame, text="使用当前输入数据生成输出数据", command=self.generate_output_data)
        generate_button4.grid(row=1, column=0, sticky=tk.W, pady=10)
        
        generate_button5 = self.add_button(self.generate_frame, text="保存输出文件", command=self.save_output_file)
        generate_button5.grid(row=1, column=1, sticky=tk.W, padx=20, pady=10)
        
        generate_button6 = self.add_button(self.generate_frame, text="复制输出数据至剪贴板", command=self.copy_output_data)
        generate_button6.grid(row=1, column=2, sticky=tk.W, padx=20, pady=10)
        
        self.clear_widgets(self.params_frame)
        self.params.clear()
        self.build_params(self.var_type.get())
        
    def show_about(self):
        info_text = (
            "YaDG 数据生成器（Yet another Data Generator）\n"
            "版本 Version: v1.1.2\n"
            "作者 Author: jensonljs(https://www.luogu.com.cn/user/1258942 or https://github.com/jensonljs)\n"
            "© 2027 jensonljs\n"
            "本作品采用 MIT License 授权。\n"
        )
        messagebox.showinfo(title="关于", message=info_text, parent=self.root)
        
    def change_type(self, _):
        generate_type = self.var_type.get()
        if generate_type == "请选择":
            self.params_frame.pack_forget()
            self.clear_widgets(self.params_frame)
            self.params.clear()
        else:
            self.params_frame.pack(fill="x", padx=20, pady=10, after=self.generate_frame)
            self.build_params(generate_type)
        
    def clear_widgets(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()
    
    def add_entry(self, frame, row, col, label, default, param_list):
        ttk.Label(frame, text=label).grid(row=row, column=col*2, sticky=tk.W, pady=10)
        var = tk.StringVar(value=default)
        entry = None
        if self.settings["style"].get() == "classic":
            entry = tk.Entry(frame, textvariable=var, width=20)
        else:
            entry = ttk.Entry(frame, textvariable=var, width=20)
        entry.grid(row=row, column=col*2+1, sticky=tk.W, pady=10)
        param_list[label] = var
        self.entries[label] = entry
        
    def add_combo(self, frame, row, col, label, values, default, param_list):
        ttk.Label(frame, text=label).grid(row=row, column=col*2, sticky=tk.W, pady=10)
        var = tk.StringVar(value=default)
        combo = ttk.Combobox(frame, values=values, textvariable=var, state="readonly", width=20)
        combo.grid(row=row, column=col*2+1, sticky=tk.W, pady=10)
        param_list[label] = var
        
    def add_check(self, frame, row, col, label, default, param_list, command=None):
        ttk.Label(frame, text=label).grid(row=row, column=col*2, sticky=tk.W, pady=10)
        var = tk.BooleanVar(value=default)
        check = None
        if self.settings["style"].get() == "classic":
            check = tk.Checkbutton(frame, variable=var, command=command)
        else:
            check = ttk.Checkbutton(frame, variable=var, command=command)
        check.grid(row=row, column=col*2+1, sticky=tk.W, pady=10)
        param_list[label] = var
        
    def add_button(self, frame, text, command):
        button = None
        if self.settings["style"].get() == "classic":
            button = tk.Button(frame, text=text, command=command)
        else:
            button = ttk.Button(frame, text=text, command=command)
        return button
    
    def choose_exe(self):
        file_path = filedialog.askopenfilename(title="选择标程可执行文件", filetypes=[("Windows 可执行文件", "*.exe"), ("所有文件", "*.*")], initialdir="./")
        if file_path:
            self.output_params["标程可执行文件路径:"].set(file_path)
        
    def build_params(self, param_type):
        self.clear_widgets(self.params_frame)
        if param_type == "数字（高精度）":
            self.add_entry(self.params_frame, 0, 0, "长度:", "5", self.params)
            self.add_combo(self.params_frame, 1, 0, "符号:", num_types, "正", self.params)
        elif param_type == "数列":
            self.add_entry(self.params_frame, 0, 0, "长度:", "5", self.params)
            self.add_entry(self.params_frame, 1, 0, "最小值:", "1", self.params)
            self.add_entry(self.params_frame, 1, 1, "最大值:", "10", self.params)
            self.add_check(self.params_frame, 2, 0, "允许值重复:", True, self.params)
        elif param_type == "字符（串）":
            self.add_entry(self.params_frame, 0, 0, "长度:", "5", self.params)
            self.add_combo(self.params_frame, 1, 0, "包含字符:", string_types, "仅小写字母", self.params)
        elif param_type == "图":
            self.add_entry(self.params_frame, 0, 0, "点数:", "5", self.params)
            self.add_entry(self.params_frame, 0, 1, "边数:", "5", self.params)
            self.add_check(self.params_frame, 1, 0, "有向:", True, self.params)
            self.add_check(self.params_frame, 1, 1, "允许重边:", False, self.params)
            self.add_check(self.params_frame, 1, 2, "允许自环:", False, self.params)
            self.add_check(self.params_frame, 2, 0, "打乱边序:", False, self.params)
            self.add_check(self.params_frame, 2, 1, "带边权:", True, self.params, self.weighted_change)
            self.add_entry(self.params_frame, 3, 0, "边权最小值:", "1", self.params)
            self.add_entry(self.params_frame, 3, 1, "边权最大值:", "10", self.params)
            
    def weighted_change(self):
        weighted = self.params["带边权:"].get()
        if weighted:
            self.entries["边权最小值:"].config(state=tk.NORMAL)
            self.entries["边权最大值:"].config(state=tk.NORMAL)
        else:
            self.entries["边权最小值:"].config(state=tk.DISABLED)
            self.entries["边权最大值:"].config(state=tk.DISABLED)
            
    def insert_text(self, text, board):
        board.config(state=tk.NORMAL)
        board.insert(tk.INSERT, str(text))
        board.config(state=tk.DISABLED)
        
    def get_param_int(self, name, positive, param_list=None):
        if param_list is None:
            param_list = self.params
        text = param_list[name].get().strip()
        name = name[:-1]
        if not text:
            self.insert_text(f"参数错误：{name}不能为空\n", self.input_data_view)
            return None
        try:
            value = int(text)
        except ValueError:
            self.insert_text(f"参数错误：{name}不是整数\n", self.input_data_view)
            return None
        if positive and value <= 0:
            self.insert_text(f"参数错误：{name}不是正整数\n", self.input_data_view)
            return None
        return value
            
    def generate_input_data_once(self):
        param_type = self.var_type.get()
        self.input_data_view.config(state=tk.NORMAL)
        self.input_data_view.delete("1.0", tk.END)
        data = ""
        if param_type == "数字（高精度）":
            length = self.get_param_int("长度:", True)
            char = self.params["符号:"].get()
            if length is None:
                return
            if char == "负" or (char == "正负" and randint(1, 2) == 1):
                data = "-"
            data += str(randint(1, 9))
            for i in range(length - 1):
                data += str(randint(0, 9))
                
        elif param_type == "数列":
            length = self.get_param_int("长度:", True)
            minimum = self.get_param_int("最小值:", False)
            maximum = self.get_param_int("最大值:", False)
            can_repeat = self.params["允许值重复:"].get()
            if length is None or minimum is None or maximum is None:
                return
            if minimum > maximum:
                self.insert_text("参数错误：最小值大于最大值", self.input_data_view)
                return
            data += str(length) + "\n"
            if (not can_repeat) and length > maximum - minimum + 1:
                self.insert_text("参数错误：数值范围大小小于长度，无法生成值不重复序列", self.input_data_view)
                return
            data += ' '.join(map(str, sum(Vector.random(length, [(minimum, maximum)], can_repeat), [])))
                
        elif param_type == "字符（串）":
            length = self.get_param_int("长度:", True)
            include_char = self.params["包含字符:"].get()
            if length is None:
                return
            charset = ""
            if include_char == "仅小写字母":
                charset = string.ascii_lowercase
            elif include_char == "仅大写字母":
                charset = string.ascii_uppercase
            elif include_char == "字母":
                charset = string.ascii_letters
            elif include_char == "字母和数字":
                charset = string.ascii_letters + string.digits
            elif include_char == "可见字符":
                charset = string.ascii_letters + string.digits + string.punctuation
            data += String.random(length, charset=charset)
        elif param_type == "图":
            points = self.get_param_int("点数:", True)
            edges = self.get_param_int("边数:", True)
            directed = self.params["有向:"].get()
            repeated_edges = self.params["允许重边:"].get()
            self_loop = self.params["允许自环:"].get()
            do_shuffle = self.params["打乱边序:"].get()
            weighted = self.params["带边权:"].get()
            if points is None or edges is None:
                return
            if not repeated_edges:
                max_edges = 0
                if not self_loop:
                    max_edges = points * (points - 1) if directed else points * (points - 1) // 2
                else:
                    max_edges = points * points if directed else points * (points + 1) // 2
                if edges > max_edges:
                    self.insert_text("参数错误：边数超过当前可生成最大边数", self.input_data_view)
                    return
            graph = None
            data += str(points) + ' ' + str(edges) + '\n'
            if weighted:
                weight_minimum = self.get_param_int("边权最小值:", False)
                weight_maximum = self.get_param_int("边权最大值:", False)
                if weight_minimum is None or weight_maximum is None:
                    return
                if weight_minimum > weight_maximum:
                    self.insert_text("参数错误：边权最小值大于边权最大值", self.input_data_view)
                    return
                graph = Graph.graph(points, edges, directed=directed, self_loop=self_loop, repeated_edges=repeated_edges, weight_limit=(weight_minimum, weight_maximum))
                data += graph.to_str(shuffle=do_shuffle)
            else:
                graph = Graph.graph(points, edges, directed=directed, self_loop=self_loop, repeated_edges=repeated_edges)
                data += graph.to_str(output=Edge.unweighted_edge, shuffle=do_shuffle)
        else:
            self.insert_text("请选择类型！", self.input_data_view)
            return
        self.insert_text(data, self.input_data_view)
        
    def save_input_file(self):
        file_name = self.input_params["生成输入文件名:"].get()
        data = self.input_data_view.get("1.0", "end-1c")
        file_path = filedialog.asksaveasfilename(initialfile=file_name + ".in", defaultextension=".in", filetypes=[("输入数据文件", "*.in"), ("文本文档", "*.txt"), ("所有文件", "*.*")])
        if file_path:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(data)
                
    def copy_input_data(self):
        data = self.input_data_view.get("1.0", "end-1c")
        self.root.clipboard_clear()
        self.root.clipboard_append(data)
        
    def generate_output_data(self):
        std_path = self.output_params["标程可执行文件路径:"].get()
        timeout_time = self.get_param_int("运行超时时间（秒）:", True, self.output_params)
        if timeout_time is None:
            return
        self.output_data_view.config(state=tk.NORMAL)
        self.output_data_view.delete("1.0", tk.END)
        if not os.path.isfile(std_path):
            self.insert_text("无法运行程序：程序不存在或路径错误", self.output_data_view)
            return
        data = self.input_data_view.get("1.0", "end-1c")
        try:
            result = subprocess.run([std_path], input=data, capture_output=True, text=True, timeout=timeout_time)
            if result.returncode != 0:
                self.insert_text("运行错误：返回码 " + str(result.returncode), self.output_data_view)
            else:
                self.insert_text(result.stdout, self.output_data_view)
        except subprocess.TimeoutExpired:
            self.insert_text("运行错误：程序运行超时", self.output_data_view)
        except Exception as e:
            self.insert_text("运行错误：未知错误 " + str(e), self.output_data_view)
        
    def save_output_file(self):
        file_name = self.output_params["生成输出文件名:"].get()
        data = self.output_data_view.get("1.0", "end-1c")
        file_path = filedialog.asksaveasfilename(initialfile=file_name + ".out", defaultextension=".out", filetypes=[("输出数据文件", "*.out"), ("文本文档", "*.txt"), ("所有文件", "*.*")])
        if file_path:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(data)
                
    def copy_output_data(self):
        data = self.output_data_view.get("1.0", "end-1c")
        self.root.clipboard_clear()
        self.root.clipboard_append(data)

if __name__ == "__main__":
    root = tk.Tk()
    app = DataGenerator(root)
    root.mainloop()