def simplify_duplicate_operators(stringinput): #step 1
    simplified_expression = ""
    duplicate_operators_chunk = "" #chunk of duplicate operators
    for i in range(len(stringinput)):
        if stringinput[i] in ["+", "-", "*", "/", "^"]:
            if duplicate_operators_chunk == "" or duplicate_operators_chunk[-1] == stringinput[i]:
                duplicate_operators_chunk += stringinput[i]
            else:
                if duplicate_operators_chunk[-1] == "-":
                    if len(duplicate_operators_chunk) % 2 == 0: #even number of negatives makes a positive
                        #if there is a plus sign on either side of the negatives or if a negative comes before
                        if not (simplified_expression[-1] in ["+", "-"] or stringinput[i] == "+"):
                            #if there isn't a + sign on either side or a - before, go ahead and replace even number of negatives with a + sign
                            simplified_expression += "+"
                    else: #odd number of negatives makes a negative
                        if simplified_expression[-1] == "-":
                            simplified_expression = simplified_expression[:-1] + "+" #replace - at the end of expression with a +
                        elif simplified_expression[-1] == "+":
                            simplified_expression = simplified_expression[:-1] + "-" #replace + at the end of expression with a -
                        else:
                            simplified_expression += "-"
                elif not (duplicate_operators_chunk[-1] == "+" and simplified_expression[-1] in ["+", "-"]):
                    #if it isn't the case that the + in chunk follows a - or + in simplified_expression
                    simplified_expression += duplicate_operators_chunk[-1]
                duplicate_operators_chunk = stringinput[i]
        else: #current character is not an operator
            if duplicate_operators_chunk == "": #if the chunk is empty
                simplified_expression += stringinput[i] #add the number or other non-operator character to expression
            else: #chunk has operators in it
                if duplicate_operators_chunk[-1] == "-":
                    if len(duplicate_operators_chunk) % 2 == 0: #even number of negatives makes a positive
                        if simplified_expression[-1] in ["+", "-"]: #if a + or - comes before the even chunk of -'s
                            simplified_expression += stringinput[i] #add the number or other non-operator character to expression
                        else: #if a + or - doesn't come before, go ahead and replace even number of negatives with a plus sign
                            simplified_expression += "+" + stringinput[i] #add the operator simplification and the current non-operator character to expression
                    else: #odd number of negatives makes a negative
                        if simplified_expression[-1] == "-":
                            #replace - at the end of expression with a +
                            simplified_expression = simplified_expression[:-1] + "+" + stringinput[i]
                        elif simplified_expression[-1] == "+":
                            #replace + at the end of expression with a -
                            simplified_expression = simplified_expression[:-1] + "-" + stringinput[i]
                        else:
                            simplified_expression += "-" + stringinput[i]
                elif duplicate_operators_chunk[-1] == "+" and simplified_expression[-1] in ["+", "-"]:
                    simplified_expression += stringinput[i] #if the + in chunk follows a - or + in simplified_expression
                else: #in this case, simply replace them with one operator of their type
                    simplified_expression += duplicate_operators_chunk[-1] + stringinput[i]
                duplicate_operators_chunk = "" #reset chunk 
    return split(simplified_expression)
def error_check(stringinput):
    pass
def split(stringinput):
    stringinput = stringinput.replace(" ", "") #getting rid of any erroneous spaces
    expression = []
    number = ""
    for i in range(len(stringinput)):
        if stringinput[i] in ["+", "-", "*", "/", "^", "(", ")", "|"]:
            if number != "": #Only append number if it has a value (will only be an empty list if the last character was an operator)
                expression.append(float(number))
            #conditions for making a number negative - a little bit abstract
            condition1 = stringinput[i] == "-" #if current operator is minus
            #if first character in expression or is an operator:
            condition2 = len(expression) == 0 or stringinput[i - 1] in ["+", "*", "/", "^", "(", ")", "|"]
            #if not the last character in stringinput (so you don't get an out of range error) and the next character is not an operator
            condition3 = i + 1 < len(stringinput) and stringinput[i + 1] not in ["+", "*", "/", "^", "(", ")", "|"]
            if condition1 and condition2 and condition3:
                number += stringinput[i]
            else:
                expression.append(stringinput[i])
                number = ""
        else:
            number += stringinput[i]
            if i == len(stringinput) - 1: #if last index
                expression.append(float(number))
    #return expression
    evaluated_expression = parenthesis(expression)
    answer = evaluated_expression[0]#only one element left at this point so gets ride of the list brackets
    if answer % 1 == 0:
        answer = int(answer) #gets rid of the .0
    return answer
def parenthesis(expression):
    '''
    List parameter
    '''
    while "(" in expression or ")" in expression or "|" in expression:
        start_index = None #starting index of parenthetical expression
        end_index = None #end index of parenthetical expression
        parenthetical_expression = None
        expression_type = None
        index = 0
        is_start_abs_bar = True #initialized to True because first absolute value bar will be the beginning of the expression
        while parenthetical_expression == None:
            if expression[index] == "(":
                start_index = index
            elif expression[index] == ")":
                end_index = index
                parenthetical_expression = expression[start_index + 1:end_index] #expression doesn't include parenthesis
                del expression[start_index:end_index + 1]
                expression_type = "standard"
            elif expression[index] == "|":
                if is_start_abs_bar: #if the abs bar starts the abs expression
                    is_start_abs_bar = False
                    start_index = index
                else: #if it completes the expression
                    end_index = index
                    parenthetical_expression = expression[start_index + 1:end_index] #expression doesn't include parenthesis
                    del expression[start_index:end_index + 1]
                    expression_type = "abs"
            index += 1
        evaluated_parenthetical_expression = exponentiate(parenthetical_expression)
        #if it's an abs expression and the inside evaluates to be negative, make it positive
        if expression_type == "abs" and str(evaluated_parenthetical_expression[0])[0] == "-":
            evaluated_parenthetical_expression = [-evaluated_parenthetical_expression[0]]
        #insert the evaluated part back into the expression, and if there are any more () or | in the expression, continue to evaluate those expressions
        expression = expression[:start_index] + evaluated_parenthetical_expression + expression[start_index:]
    return exponentiate(expression)
def exponentiate(expression):
    '''
    Also a list parameter
    '''
    exponential_expression = []
    index = len(expression) - 1 #start at end index because we need to work backwards to evaluate exponentials
    while index >= 0:
        if expression[index] == "^":
            power = float(expression[index - 1]) ** float(exponential_expression[0])
            exponential_expression.pop(0)
            exponential_expression.insert(0, power)
            index -= 2
        else:
            exponential_expression.insert(0, expression[index])
            index -= 1
    return multiply_and_divide(exponential_expression)
def multiply_and_divide(expression):
    '''
    Also a list parameter
    '''
    evaluated_expression = []
    index = 0
    while index < len(expression):
        if expression[index] == "*":
            if expression[index + 1] == "-": #if you have something like [2, "*", "-", , "(", -3, ")"] converted to [2, "*", "-", -3]
                product = float(evaluated_expression[-1]) * float(0 - expression[index + 2])
                index += 3
            else:
                product = float(evaluated_expression[-1]) * float(expression[index + 1])
                index += 2
            evaluated_expression.pop()
            evaluated_expression.append(product)
        elif expression[index] == "/":
            if expression[index + 1] == "-": #if you have something like [2, "/", "-", , "(", -3, ")"] converted to [2, "/", "-", -3]
                quotient = float(evaluated_expression[-1]) / float(0 - expression[index + 2])
                index += 3
            else:
                quotient = float(evaluated_expression[-1]) / float(expression[index + 1])
                index += 2
            evaluated_expression.pop()
            evaluated_expression.append(quotient)
        else:
            if len(evaluated_expression) > 0 and type(expression[index]) == type(evaluated_expression[-1]):
                '''If the current element in the expression list, and the last element of the evaluated_expression list, 
                are both the same type, then they must be numbers, since no two operators will fall next to each other, except for parenthesis,
                which have been stripped anyway by the parenthesis function. This means that one of the numbers must be the evaluation of a parenthetical
                expression. So we have gone through an evolution like this: 5(3*2) -> [5, '(', 3, '*', 2, ')'] -> [5, 6]. Because 5(3*2) is 5(6),
                and we treat 5(6) as multiplication, then if we have two numbers that are adjacent, we need to multiply them.
                '''
                product = float(expression[index]) * float(evaluated_expression[-1])
                evaluated_expression.pop()
                evaluated_expression.append(product)
                index += 1
            else:
                evaluated_expression.append(expression[index])
                index += 1
    return add_and_subtract(evaluated_expression)
def add_and_subtract(expression):
    '''
    Also a list parameter
    '''
    evaluated_expression = []
    index = 0
    while index < len(expression):
        if expression[index] == "+":
            sum = float(evaluated_expression[-1]) + float(expression[index + 1])
            evaluated_expression.pop()
            evaluated_expression.append(sum)
            index += 2
        elif expression[index] == "-":
            '''
            In version 1 I was testing to see if the minus sign is the first character in the list, but I later added some conditions in split()
            that turn - and a number into a negative number if the - comes after another operator, or if it's at the beginning of the expression.
            '''
            difference = float(evaluated_expression[-1]) - float(expression[index + 1])
            evaluated_expression.pop()
            evaluated_expression.append(difference)
            index += 2
        else:
            evaluated_expression.append(expression[index])
            index += 1
    return evaluated_expression
def main():
    print(simplify_duplicate_operators(input("This calculator evaluates via order of operations. Use ^ for exponentiation and * for multiplication.\nParenthesis allowed. Can multiply numbers by putting them in parenthesis: (2)2, 2(2), and (2)(2) are all valid syntax.\nUse vertical bars for absolute value. Enter a mathematical expression: ")))
    proceed = input("Would you like to continue using the calculator? y for yes, n for no: ")
    while proceed == "y" or proceed != "n":
        if proceed == "y":
            print(simplify_duplicate_operators(input("Enter a mathematical expression: ")))
            proceed = input("Would you like to continue using the calculator? y for yes, n for no: ")
        else:
            proceed = input("Invalid input. Would you like to continue using the calculator? y for yes, n for no: ")
    print("Exiting calcuator.")
if __name__ == "__main__":
    main()
