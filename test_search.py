import unittest
from search import MessageIndex, linear_search


class SearchTests(unittest.TestCase):
    def check(self, texts, query, expected):
        messages = [{'name': 'User', 'message': t} for t in texts]
        index = MessageIndex()
        for message in messages:
            index.add(message)
        self.assertEqual(linear_search(messages, query), expected and [messages[i] for i in expected] or [])
        self.assertEqual(index.search(query), linear_search(messages, query))

    def test_empty(self):
        self.check([], 'physics', [])
        self.check(['physics'], '', [])

    def test_case_and_punctuation(self):
        self.check(['Физика!', 'физика физика', 'геофизика'], 'ФИЗИКА', [0, 1])

    def test_order_and_missing(self):
        self.check(['math', 'physics', 'math'], 'math', [0, 2])
        self.check(['math'], 'missing', [])
        self.check(['math'], 'math physics', [])


if __name__ == '__main__':
    unittest.main()
