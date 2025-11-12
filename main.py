from dict_commands import show_dictionary, add_new_word, update_dictionary, delete_from_dictionary

def start():
    commands = {
        1: 'Show dictionary',
        2: 'Add new word',
        3: 'Update dictionary',
        4: 'Delete from dictionary',
    }

    actions = {
        1: show_dictionary,
        2: add_new_word,
        3: update_dictionary,
        4: delete_from_dictionary
    }

    while True:
        user_route = int(input(f"Choose a command: \n"
                            f"{'\n'.join(f'{k}: {v}' for k, v in commands.items())} \n"))

        if actions.get(user_route):
            actions.get(user_route)()


if __name__ == '__main__':
    start()