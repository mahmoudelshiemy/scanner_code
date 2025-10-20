The Scanner (lexical analyzer) is the first front-end phase of the compiler. It reads source text, groups characters into meaningful tokens (identifiers, keywords, literals, operators, delimiters, comments), and emits a token stream for the parser. The scanner isolates low-level input details (whitespace, comments, character escapes) and performs basic lexical validation so later phases can work with a clean, typed sequence.

Responsibilities

Read input source file(s) and produce an ordered stream of tokens.

Recognize language tokens: identifiers, keywords, integer/float/string literals, operators, punctuation, and comments.

Classify tokens with types and carry useful attributes (lexeme, literal value, source position: line/column/offset).

Handle lexical errors (unclosed string, illegal character, malformed number) and report them with clear location info.

Skip or return comment/whitespace tokens depending on configuration (e.g., --emit-comments).

Support simple lookahead for multi-character operators (e.g., ==, <=, ++) and longest-match rules.

Input / Output

Input: plain source code file (UTF-8).

Output: a sequence of token objects (JSON, plain text, or in-memory structs), each containing:

type (e.g., IDENT, INT_LITERAL, PLUS, IF, STRING_LITERAL)

lexeme (original substring)

value (parsed literal where applicable)

line and column (start position)

optional raw/escaped for string contents

Features

Deterministic, linear-time scanning (single pass).

Configurable token set via a central token table.

Unicode-aware identifier handling (if language requires).

Configurable error recovery policy (stop-on-first / collect-and-continue).

Unit-tested tokenization for edge cases: escape sequences, numeric edge forms, nested comments (if language supports).
