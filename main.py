from lexer import tokenize

def main():
    input_string= input("Enter an ODE (e.g. y' = 2x + 3y): ")
    tokens= tokenize(input_string)
    for t in tokens:
        print(t)

if __name__=="__main__":    main()





