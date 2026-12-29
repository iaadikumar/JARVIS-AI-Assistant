import random


def select_song_index(answer, song_count):
    if song_count <= 0:
        return None

    answer = answer.lower().strip()
    number_text = answer
    if answer.startswith('number'):
        number_text = answer[len('number'):].strip()
    if number_text.isdecimal():
        number = int(number_text)
        return number - 1 if 1 <= number <= song_count else None

    if answer in ('random', 'you choose'):
        return random.randrange(song_count)

    return None
