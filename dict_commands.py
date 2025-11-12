import json

FILE_NAME = 'dictionary.json'

def save_dictionary(updated_dictionary: list):
    with open(FILE_NAME, 'w') as f:
        json.dump(updated_dictionary, f)

def get_dictionary():
    try:
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            return list(json.load(f))
    except FileNotFoundError:
        with open(FILE_NAME, 'w', encoding='utf-8') as f:
            json.dump([], f)
            return []

def show_dictionary():
    dictionary = get_dictionary()

    show_words(dictionary)

def show_words(words: list):
    for index, word in enumerate(words, start=1):
        language = word['word']['language']
        word_name = word['word']['name']
        translations = ', '.join(
            f"{t['language']}:{t['name']}" for t in word['translations']
        )

        print(f"{index}. {language}:{word_name} ({translations})")

def add_new_word():
    dictionary = get_dictionary()

    word_language = input('Enter word language: ')
    word_name = input('Enter word name: ')
    translations = add_translations()

    word_data = {
        'word': {'language': word_language, 'name': word_name},
        'translations': translations
    }

    dictionary.append(word_data)
    save_dictionary(dictionary)

def add_translations():
    translations = []
    translations_process = True
    while translations_process:
        word_translation_language = input('Enter word translation language: ')
        word_translation = input('Enter word translation: ')

        translations.append({
            'language': word_translation_language,
            'name': word_translation,
        })
        translations_process = str(input('Add another one? y/n: ')) == 'y'

    return translations

def update_dictionary():
    dictionary = get_dictionary()

    while True:
        updating_word = input('Enter word name: ')
        found_words = [word for word in dictionary
                       if word['word']['name'] == updating_word]

        if len(found_words) == 0:
            print('Word name not found.')
            continue

        chosen_word_index = choose_word(found_words)

        update_type = int(input('1. Update word name \n'
                            '2. Update translations \n'))

        if update_type == 1:
            update_word(found_words[chosen_word_index - 1]['word'])
        elif update_type == 2:
            translations = found_words[chosen_word_index - 1]['translations']
            chosen = choose_translation(translations)
            update_word(translations[chosen - 1])

        print('Updated!')
        save_dictionary(dictionary)
        break

def choose_word(words: list):
    try:
        print('Choose a word from the following list: \n')
        show_words(words)

        return int(input('Enter number to continue: '))
    except Exception:
        print('Enter number: ')
        choose_word(words)

def update_word(word: dict):
    try:
        new_word_name = str(input('Enter new word name: '))
        word['name'] = new_word_name
    except ValueError:
        print('Invalid input.')
        update_word(word)


def choose_translation(translations: list):
    try:
        print('Choose a translation from the following list: \n')
        show_translations(translations)

        return int(input('Enter number to continue: '))
    except ValueError:
        print('Invalid input.')
        choose_translation(translations)

def show_translations(translations: list):
    for index, translations in enumerate(translations, start=1):
        language = translations['language']
        word_name = translations['name']

        print(f"{index}. {language}:{word_name}")

def delete_from_dictionary():
    dictionary = get_dictionary()

    while True:
        deletion_word = str(input('Enter word name: '))
        found_words = [word for word in dictionary
                       if word['word']['name'] == deletion_word]

        if len(found_words) == 0:
            print('Not found.')
            continue

        chosen_word_index = choose_word(found_words)
        chosen_word = found_words[chosen_word_index - 1]

        delete_type = int(input('1. Delete word \n'
                                '2. Delete translation \n'))
        if delete_type == 1:
            delete_word(dictionary, dictionary.index(chosen_word))
        elif delete_type == 2:
            translations = found_words[chosen_word_index - 1]['translations']
            chosen_t_index = choose_translation(translations)
            delete_translation(dictionary, dictionary.index(chosen_word), chosen_t_index - 1)

        print('Deleted!')
        save_dictionary(dictionary)
        break


def delete_word(dictionary: list, index: int):
    del dictionary[index]

def delete_translation(dictionary: list, index: int, translation_index: int):
    del dictionary[index]['translations'][translation_index]