import tkinter as tk
from tkinter import scrolledtext
import re

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value


class LexicalAnalyzer:
    def __init__(self, input_text):
        self.input = input_text
        self.current_char = input_text[0]
        self.position = 0 

    def advance(self):
        self.position += 1
        if self.position < len(self.input):
            self.current_char = self.input[self.position]
        else:
            self.current_char = None

    def is_whitespace(self, char):
        return re.match(r'\s', char)

    def is_letter(self, char):
        return re.match(r'[a-zA-Z]', char)

    def is_digit(self, char):
        return re.match(r'\d', char)

    def is_operator(self, char):
        operators = ['+', '-', '=', '<', '>', '!', '==', '!=', '<=', '>=']
        return char in operators

    def get_next_token(self):
        while self.current_char is not None:
            if self.is_whitespace(self.current_char):
                self.advance()
                continue

            elif self.is_letter(self.current_char):
                keywords = ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break',
                            'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'False', 'finally',
                            'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'None',
                            'not', 'or', 'pass', 'raise', 'return', 'True', 'try', 'while', 'with', 'yield']
                letter = ''
                while self.current_char and (self.is_letter(self.current_char) or self.is_digit(self.current_char)):
                    letter += self.current_char
                    self.advance()

                if letter in keywords:
                    return Token('KEYWORD', letter)
                else:
                    return Token('IDENTIFIER', letter)

            elif self.is_digit(self.current_char):
                number = ''
                while self.current_char and self.is_digit(self.current_char):
                    number += self.current_char
                    self.advance()
                return Token('NUMBER', number)
            
            elif self.is_operator(self.current_char):
                operator = self.current_char
                self.advance()
                if operator in ['=', '!', '<', '>'] and self.current_char == '=':
                    operator += self.current_char
                    self.advance()
                return Token('OPERATOR', operator)
            
            else:
                special_char = self.current_char
                self.advance()
                return Token('SPECIAL', special_char)

        return Token('EOF', None)


class Parser:
    def __init__(self, t_value, t_type):
        self.t_value = t_value
        self.t_type = t_type
        self.current_value = t_value[0]
        self.current_type = t_type[0]
        self.position = 0
        self.compare_op = ['==', '!=', '>', '<', '>=', '<=']
        self.operations = ['+', '-', '*', '/', '**']

    def advance(self):
        self.position += 1
        if self.position < len(self.t_value):
            self.current_value = self.t_value[self.position]
            self.current_type = self.t_type[self.position]
        else:
            self.current_value = None
            self.current_type = None
            
    def condition(self):
        if self.current_type in ['IDENTIFIER', 'NUMBER']:
            self.advance()
            if self.current_value in self.compare_op:
                self.advance()
                if self.current_type in ['IDENTIFIER', 'NUMBER']:
                    self.advance()
                    return True
        return False
    
    def assignment(self):
        if self.current_type == 'IDENTIFIER':
            self.advance()
            if self.current_value in ['++', '--']:
                self.advance()
                return self.current_value == ';'
            elif self.current_value == '=':
                self.advance()
                while self.current_type in ['IDENTIFIER', 'NUMBER'] or self.current_value in self.operations:
                    self.advance()
                return self.current_value == ';'
        elif self.current_value in ['++', '--']:
            self.advance()
            return self.current_type == 'IDENTIFIER' and self.advance() and self.current_value == ';'
        return False
    
    def statement(self):
        if self.current_value == '(':
            self.advance()
            if self.condition():
                if self.current_value == ')':
                    self.advance()
                    if self.current_value == '{':
                        self.advance()
                        while self.assignment():
                            self.advance()
                        return self.current_value == '}'
        return False
    
    def if_statement(self):
        if self.current_value == 'if':
            self.advance()
            return self.statement()
        return False
    
    def while_statement(self):
        if self.current_value == 'while':
            self.advance()
            return self.statement()
        return False


# Tkinter GUI setup
def analyze():
    input_text = entry.get("1.0", tk.END).strip()
    lexer = LexicalAnalyzer(input_text)

    # Tokenize input
    t_name, t_type = [], []
    token = lexer.get_next_token()
    while token.type != 'EOF':
        t_name.append(token.value)
        t_type.append(token.type)
        output_text.insert(tk.END, f"<Token Type: {token.type}, Value: {token.value}>\n")
        token = lexer.get_next_token()

    # Parse tokens
    parser = Parser(t_name, t_type)
    parse_result = parser.if_statement() or parser.while_statement()
    output_text.insert(tk.END, f"\nParse Result: {'Valid' if parse_result else 'Invalid'}\n")


root = tk.Tk()
root.title("Lexical Analyzer and Parser")

# Input text area
entry = scrolledtext.ScrolledText(root, width=60, height=10)
entry.pack(pady=10)

# Button to analyze input
analyze_button = tk.Button(root, text="Analyze", command=analyze)
analyze_button.pack()

# Output text area
output_text = scrolledtext.ScrolledText(root, width=60, height=15)
output_text.pack(pady=10)

root.mainloop()
