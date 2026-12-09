import functools


def only_strings(func):
    @functools.wraps(func)
    def decorator_wrapper(*args, **kwargs):
        print(args[0])
        new_list = list(args[0])

        for idx, e in enumerate(new_list):
            new_list[idx] = str(e)

        args = (new_list,)
        return func(*args, **kwargs)

    return decorator_wrapper


@only_strings
def string_joined(list_of_strings):
    return ", ".join(list_of_strings), type(list_of_strings)

print(string_joined(["hello", "everyone"]))