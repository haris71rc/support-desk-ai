import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z]+", text.casefold())


def build_vocabulary(documents: list[str]) -> list[str]:
    words: set[str] = set()

    for document in documents:
        words.update(tokenize(document))

    return sorted(words)


def vectorize(text: str, vocabulary: list[str]) -> list[int]:
    counts = Counter(tokenize(text))
    return [counts[word] for word in vocabulary]


def dot_product(left: list[int], right: list[int]) -> int:
    return sum(
        left_value * right_value
        for left_value, right_value in zip(left, right, strict=True)
    )


def main() -> None:
    documents = [
        "reset my password",
        "forgot my password",
        "cannot access my account",
    ]

    vocabulary = build_vocabulary(documents)
    vectors = [vectorize(document, vocabulary) for document in documents]

    print(f"Vocabulary: {vocabulary}")
    print(f"Matrix shape: {len(vectors)} × {len(vocabulary)}")

    for document, vector in zip(documents, vectors, strict=True):
        print(f"{document!r} → {vector}")

    query = "password password reset"
    query_vector = vectorize(query, vocabulary)

    print(f"\nQuery: {query!r}")
    print(f"Query vector: {query_vector}")

    for document, vector in zip(documents, vectors, strict=True):
        score = dot_product(query_vector, vector)
        print(f"score={score} | {document}")


if __name__ == "__main__":
    main()