from functions.get_files_info import get_files_info


def print_info(func):
    def wrapper(*args):
        result = func(args[0], args[1])
        print(
            f"Result for {"current" if args[1] == "." else f"'{args[1]}'"} directory:"
        )
        for line in result.splitlines():
            print("  ", line)
        return

    return wrapper


print_ = print_info(get_files_info)
print_("calculator", ".")
print_("calculator", "pkg")
print_("calculator", "/bin")
print_("calculator", "../")
