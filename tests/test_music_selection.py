import unittest
from unittest.mock import patch

from music_selection import select_song_index


class SelectSongIndexTests(unittest.TestCase):
    def test_numbered_selection_accepts_bare_and_labeled_numbers(self):
        self.assertEqual(select_song_index('3', 3), 2)
        self.assertEqual(select_song_index('number 3', 3), 2)

    def test_random_selection_uses_playlist_bounds(self):
        for answer in ('random', 'you choose'):
            with self.subTest(answer=answer):
                with patch('music_selection.random.randrange', return_value=2) as choose:
                    self.assertEqual(select_song_index(answer, 4), 2)
                    choose.assert_called_once_with(4)

    def test_invalid_and_out_of_range_answers_do_not_select_a_song(self):
        for answer in ('', 'play a song', 'number', '0', 'number 0', '4', 'number 4'):
            with self.subTest(answer=answer):
                self.assertIsNone(select_song_index(answer, 3))

    def test_negated_random_request_does_not_select_a_song(self):
        with patch('music_selection.random.randrange') as choose:
            self.assertIsNone(select_song_index('not random', 3))
            choose.assert_not_called()

    def test_empty_playlist_never_selects_a_song(self):
        with patch('music_selection.random.randrange') as choose:
            self.assertIsNone(select_song_index('random', 0))
            self.assertIsNone(select_song_index('number 1', 0))
            choose.assert_not_called()


if __name__ == '__main__':
    unittest.main()
