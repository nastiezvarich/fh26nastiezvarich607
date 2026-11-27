import re
from collections import defaultdict


def words(text):
    return set(re.findall(r'\w+', text.casefold()))


def query_word(query):
    query = query.strip().casefold()
    return query if re.fullmatch(r'\w+', query) else None


def linear_search(messages, query):
    word = query_word(query)
    if word is None:
        return []
    return [msg for msg in messages if word in words(msg['message'])]


class MessageIndex:
    def __init__(self):
        self.postings = defaultdict(list)

    def add(self, message):
        for word in words(message['message']):
            self.postings[word].append(message)

    def search(self, query):
        word = query_word(query)
        return list(self.postings.get(word, [])) if word else []
