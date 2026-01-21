"""
练习运行器

用于运行练习和查看答案的对比工具。

使用方法：
    python run_exercises.py                    # 显示菜单
    python run_exercises.py --exercise 1       # 运行练习1
    python run_exercises.py --answer 1         # 查看练习1答案
    python run_exercises.py --compare 1        # 对比练习1和答案
"""

import sys
from pathlib import Path


# 练习列表
EXERCISES = {
    1: {
        "name": "基础语法和数据类型",
        "module": "exercise1-basic-syntax",
        "solution": "solution1-basic-syntax"
    },
    2: {
        "name": "控制流",
        "module": "exercise2-control-flow",
        "solution": "solution2-control-flow"
    },
    3: {
        "name": "函数",
        "module": "exercise3-functions",
        "solution": "solution3-functions"
    },
    4: {
        "name": "类和对象",
        "module": "exercise4-classes",
        "solution": "solution4-classes"
    },
    5: {
        "name": "Python特有特性",
        "module": "exercise5-python-features",
        "solution": "solution5-python-features"
    },
    6: {
        "name": "综合练习",
        "module": "exercise6-comprehensive",
        "solution": "solution6-comprehensive"
    }
}


def print_menu():
    """打印菜单"""
    print("=" * 60)
    print(" " * 15 + "Python练习运行器")
    print("=" * 60)
    print()
    print("可用练习:")
    for num, info in EXERCISES.items():
        print(f"  {num}. {info['name']}")
    print()
    print("命令:")
    print("  --exercise <n>     运行练习n")
    print("  --answer <n>       运行练习n的答案")
    print("  --compare <n>      对比运行练习n和答案")
    print("  --list             列出所有练习")
    print("  --help             显示帮助")
    print()


def run_module(module_name: str, is_solution: bool = False):
    """运行指定模块"""
    try:
        if is_solution:
            # 导入答案模块
            from solutions import solution1_basic_syntax
        else:
            # 导入练习模块
            module = __import__(module_name)
    except ImportError as e:
        print(f"错误: 无法导入模块 {module_name}")
        print(f"详细信息: {e}")
        return

    # 运行测试函数
    test_functions = [
        'test_exercise_1_2',
        'test_exercise_1_3',
        'test_get_grade',
        'test_factorial',
        'test_is_prime',
        'test_basic_functions',
        'test_create_email',
        'test_variable_args',
        'test_lambda',
        'test_basic_rectangle',
        'test_inheritance',
        'test_special_methods',
        'test_list_comprehensions',
        'test_generator',
        'test_decorator',
        'test_context_manager',
        'test_calculator',
        'test_student_manager',
        'test_file_processor'
    ]

    module = __import__(module_name)

    # 查找并运行测试函数
    found_tests = False
    for func_name in test_functions:
        if hasattr(module, func_name):
            found_tests = True
            func = getattr(module, func_name)
            try:
                func()
            except Exception as e:
                print(f"{func_name} 执行出错: {e}")

    if not found_tests:
        # 没有测试函数，直接运行模块
        print(f"运行 {module_name}...")
        print()


def compare_exercise(exercise_num: int):
    """对比练习和答案"""
    if exercise_num not in EXERCISES:
        print(f"错误: 练习 {exercise_num} 不存在")
        return

    info = EXERCISES[exercise_num]
    print(f"\n{'='*60}")
    print(f"对比练习: {info['name']}")
    print(f"{'='*60}\n")

    print("先运行练习...")
    print("-" * 60)
    run_module(info['module'], is_solution=False)

    print("\n\n再运行答案...")
    print("-" * 60)
    run_module(info['solution'], is_solution=True)


def list_exercises():
    """列出所有练习及其文件位置"""
    print("\n练习文件列表:")
    print("-" * 60)
    for num, info in EXERCISES.items():
        print(f"\n{num}. {info['name']}")
        print(f"   练习文件: exercises/{info['module']}.py")
        print(f"   答案文件: exercises/solutions/{info['solution']}.py")


def main():
    """主函数"""
    if len(sys.argv) < 2:
        # 显示菜单
        print_menu()
        print("\n请输入练习编号运行对应练习:")
        try:
            choice = input("练习编号 (1-6, 或 'q' 退出): ").strip()
            if choice.lower() == 'q':
                return

            exercise_num = int(choice)
            if exercise_num in EXERCISES:
                compare_exercise(exercise_num)
            else:
                print(f"无效的练习编号: {exercise_num}")
        except ValueError:
            print("请输入有效的数字")
        return

    # 解析命令行参数
    arg = sys.argv[1]

    if arg == '--help' or arg == '-h':
        print_menu()
    elif arg == '--list':
        list_exercises()
    elif arg == '--exercise':
        if len(sys.argv) < 3:
            print("请指定练习编号")
            return
        num = int(sys.argv[2])
        if num in EXERCISES:
            run_module(EXERCISES[num]['module'])
        else:
            print(f"练习 {num} 不存在")
    elif arg == '--answer':
        if len(sys.argv) < 3:
            print("请指定练习编号")
            return
        num = int(sys.argv[2])
        if num in EXERCISES:
            print(f"\n{'='*60}")
            print(f"运行答案: {EXERCISES[num]['name']}")
            print(f"{'='*60}\n")
            run_module(EXERCISES[num]['solution'], is_solution=True)
        else:
            print(f"练习 {num} 不存在")
    elif arg == '--compare':
        if len(sys.argv) < 3:
            print("请指定练习编号")
            return
        num = int(sys.argv[2])
        compare_exercise(num)
    else:
        print(f"未知参数: {arg}")
        print("使用 --help 查看帮助")


if __name__ == "__main__":
    main()
