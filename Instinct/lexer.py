# Esta es mi clase tokens, es básicamente la clase que representa a los tokens, consta de tipo (str con el tipo del token)
# valor (en caso de que el tipo de token amerite tener valor) y un método para poder printearlos en pantalla
# eso es todo

class Token:
    def __init__(self, _type, row, col, value=None) -> None:
        self.type = _type
        self.value = value
        self.pos=(row,col)

    def __repr__(self):
        if self.value!=None:
            return f"{self.type}[{self.value}][{self.pos[0]},{self.pos[1]}]"
        return f"{self.type}[{self.pos[0]},{self.pos[1]}]"

"""
Este es el lexer, irá consumiendo caracter por caracter. si se encuentra con un caracter que representa un token completo (eso depende de las
specs que me dieron en el trabajo) entonces lo convierte y continúa, si no, trata de hacer peek a los siguiente o siguientes tokens para 
decidir que tipo de token es, y continúa desde el último elemento 
"""

class lexer:
    def __init__(self, text):
        self.text = text
        self.pos = -1
        self.current_char = ""
        self.advance()

        self.allowed_after_id=[" ","\n",":","_","-","(",")",",",None]
        self.allowed_after_num=[" ","\n","+","-","/","*",",","%",")",None]

        self.row=1
        self.col=1

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def peek(self):
        return self.text[self.pos+1] if self.pos+1 < len(self.text) else None

    def lex(self):
        tokens = []

        while self.current_char != None:
            if self.current_char == "+":
                tokens.append(Token("SUM",self.row,self.col))

            elif self.current_char == "-":
                tokens.append(Token("MINUS",self.row,self.col))

            elif self.current_char == "*":
                tokens.append(Token("MULT",self.row,self.col))

            elif self.current_char == "/":
                tokens.append(Token("DIVIDE",self.row,self.col))

            elif self.current_char == "%":
                tokens.append(Token("MOD",self.row,self.col))

            elif self.current_char == ":":
                tokens.append(Token("DOTS",self.row,self.col)) #yo me pregunto que hacer con los puntitos, si mantenerlos dentro de los ids o que

            elif self.current_char == "(":
                tokens.append(Token("LEFT_PAREN",self.row,self.col))

            elif self.current_char == ")":
                tokens.append(Token("RIGHT_PAREN",self.row,self.col))

            elif self.current_char == ",":
                tokens.append(Token("COMMA",self.row,self.col))

            elif self.current_char.isdigit():
                tokens.append(self.create_num()) # tegno que revisar create num con un menos como trabaja
                                                    # DONE eso lo handlea el parser
            elif self.current_char == "\"":
                aux=self.create_string()
                tokens.append(Token("STRING",aux,self.row,self.col))

            elif self.current_char.isalpha() or self.current_char=="_":
                aux=self.create_id()

                if aux=="goto":
                    tokens.append(Token("GOTO",self.row,self.col))
                elif aux=="if":
                    tokens.append(Token("IF",self.row,self.col))
                elif aux=="and":
                    tokens.append(Token("AND",self.row,self.col))
                elif aux=="or":
                    tokens.append(Token("OR",self.row,self.col))
                elif aux=="not":
                    tokens.append(Token("NOT",self.row,self.col))
                else: tokens.append(Token("ID",self.row,self.col,aux))


            elif self.current_char == "<":
                if self.peek()=="=":
                    tokens.append(Token("MINOR_EQUALS",self.row,self.col))
                    self.advance()
                else:
                    tokens.append(Token("MINOR",self.row,self.col))

            elif self.current_char == ">":
                if self.peek()=="=":
                    tokens.append(Token("MAJOR_EQUALS",self.row,self.col))
                    self.advance()
                else:
                    tokens.append(Token("MAJOR",self.row,self.col))

            elif self.current_char == "=":
                if self.peek()=="=":
                    tokens.append(Token("EQUALS",self.row,self.col))
                    self.advance()
                else:
                    tokens.append(Token("ASIGN",self.row,self.col))

            elif self.current_char == "!":
                if self.peek()=="=":
                    tokens.append(Token("UNEQUALS",self.row,self.col))
                    self.advance()
                else:
                    tokens.append(Token("Invalid character",self.row,self.col))
            
            elif self.current_char == "\n": #por ahora pass, no sé qué necesitaré en un futuro hacer con los saltos de línea
                self.row+=1
                self.column=0

            elif self.current_char == " ":
                pass

            elif self.current_char in "\r\t":
                pass

            elif self.current_char == "#":
                self.handle_comment()

            else:
                tokens.append("Invalid character")

            self.advance()

        return tokens

#revisar esta función más tarde
    def create_num(self):
        dot_count=0
        number=""

        while True:
            if self.current_char==".":
                if dot_count==1: return "invalid number" # esto esta hecho para romperse en cuanto encuentre un numero invalido
                dot_count+=1                             # lo mantendre asi hasta que este comodo para arrastrar errores

            number+=self.current_char

            check=self.peek()
            if not(check is not None and (check.isdigit() or check==".")):
                break

            self.advance()

        if check not in self.allowed_after_num:
            return "invalid syntax"

        if dot_count: return Token("FLOAT",self.row,self.col,float(number))
        return Token("INT",self.row,self.col,int(number))

    def create_id(self):
        id=""

        while True:
            id+=self.current_char
            check=self.peek()
            if not (check!=None and (check.isalpha() or check.isdigit()) or  check=="_"):
                break
            self.advance()

        if check not in self.allowed_after_id:

            return "invalid syntax"

        return id

    def create_string(self):
        string=""
        self.advance()        

        while(self.current_char!='"' and self.current_char!=None and self.current_char!="\n"):
            string+=self.current_char
            self.advance()

        if self.current_char==None:
            return "unterminated string literal"

        if self.current_char=="\n":
            return "string literals have to end in one line"

        return string

    def handle_comment(self): #puedo quitar peek y poner current!=None
        while(self.current_char!="\n" and self.peek()!=None): #me preocupa que pasa
            self.advance() # cuando llego al fin o llego al salto



with open ("./creatures/uruk.ins",'r') as archive:
    text=archive.read()

L=lexer(text)
print(L.lex())