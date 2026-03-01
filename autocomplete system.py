from collections import defaultdict


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.frequency = 0


class AutocompleteSystem:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        word = word.lower()

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_end = True
        node.frequency += 1

    def _dfs(self, node, prefix, results):
        if node.is_end:
            results.append((prefix, node.frequency))

        for char, child in node.children.items():
            self._dfs(child, prefix + char, results)

    def autocomplete(self, prefix, top_n=5):
        node = self.root
        prefix = prefix.lower()

        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._dfs(node, prefix, results)

        # Sort by frequency (descending)
        results.sort(key=lambda x: (-x[1], x[0]))

        return [word for word, freq in results[:top_n]]


# ---------------- CLI Interface ---------------- #

def main():
    system = AutocompleteSystem()

    # Preload some words
    sample_words = [
        "apple", "app", "application", "apply",
        "banana", "band", "bandana",
        "cat", "cater", "catering",
        "dog", "doll", "dolphin"
    ]

    for word in sample_words:
        system.insert(word)

    while True:
        print("\n==== AUTOCOMPLETE SYSTEM ====")
        print("1. Add Word")
        print("2. Search Prefix")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            word = input("Enter word to add: ")
            system.insert(word)
            print("Word added successfully.")

        elif choice == "2":
            prefix = input("Enter prefix: ")
            suggestions = system.autocomplete(prefix)

            if suggestions:
                print("Suggestions:")
                for word in suggestions:
                    print("-", word)
            else:
                print("No suggestions found.")

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()