
print("hello World!")
print()
print("how are you all")

print("hi \nall")
print("\\")
print("how \nare you")
print()

print("Hello World","Are you happy?","Way to go")
print()

print("My name is", "Palanivel.", end=" ")
print("Vidhya Palanivel.")
print()

print("My name is", end=" ")
print("Vidhya Palanivel.")
print()

print("My name is", "Vidhya Palanivel.", "I like flowers.", "I love my family.", end="")
print()

print("My", "name", "is", "Vidhya", sep="-")
print()

print("My", "name", "is", "Vidhya", sep="-", end="*")
print()

print("My", "name", "is", "Vidhya", sep="-", end="\n")

print()

print("Programming","Essentials","in", sep="***", end="...")
print("Python")

###################
print("original version:")
###################
print("    *")
print("   * *")
print("  *   *")
print(" *     *")
print("***   ***")
print("  *   *")
print("  *   *")
print("  *****")
###################
print("with fewer 'print()' invocations:")
###################
print("    *\n   * *\n  *   *\n *     *\n***   ***")
print("  *   *\n  *   *\n  *****")
###################
print("higher")
###################
print("              *")
print("             * *")
print("            *   *")
print("           *     *")
print("          *       *")
print("         *         *")
print("        *           *")
print("       *             *")
print("      *               *")
print("     *                 *")
print("    *                   *")
print("   *                     *")
print("  *                       *")
print(" *                         *")
print("**********         **********")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         *         *")
print("         ***********")
########################
print("doubled")
########################
print("              *              "*2)
print("             * *             "*2)
print("            *   *            "*2)
print("           *     *           "*2)
print("          *       *          "*2)
print("         *         *         "*2)
print("        *           *        "*2)
print("       *             *       "*2)
print("      *               *      "*2)
print("     *                 *     "*2)
print("    *                   *    "*2)
print("   *                     *   "*2)
print("  *                       *  "*2)
print(" *                         * "*2)
print("**********         **********"*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         *         *         "*2)
print("         ***********         "*2)

#############################
print(0o123)
print(0x123)
print(0.0000000000000000000001)
print("I like \"Monty Python\" -- backslash is escaping character which omits apostrophe while executing")
print('I like "Monty Python"')
print("I like 'Monty Python'-- this is wrong because we need double quotes or apostrophe")
###########Strings can be empty ###########
print('')
print("")
############Boolean################
print(True > False)
print(True < False)
print(1011)
print((2 % -4), (2 % 4), (2 ** 3 ** 2))
print(1//2)
###################################
print()
kilometers = 12.25
miles = 7.38

miles_to_kilometers = miles * 1.61
kilometers_to_miles = kilometers / 1.61

print(miles, "miles is", round(miles_to_kilometers, 2), "kilometers")
print(kilometers, "kilometers is", round(kilometers_to_miles, 2), "miles")

###################################
print()
fahrenheit = 82
celsius = 18

fahrenheit_to_celsius = (fahrenheit - 32)/1.8
celsius_to_fahrenheit = (celsius * 1.8) + 32

print(fahrenheit, "fahrenheit is", round(fahrenheit_to_celsius, 2), "celsius")
print(celsius, "celsius is", round(celsius_to_fahrenheit, 2), "fahrenheit")

##############variable declaration #####################
var = 2
var = 3
print(var)

############# 3x3 - 2x2 + 3x - 1 ######################
x = 0
x = float(x)
y = 3 * x**3 - 2 * x**2 + 3 * x -1
print("y", y)

x = 1
x = float(x)
y = 3 * x**3 - 2 * x**2 + 3 * x -1
print("y", y)

x = -1
x = float(x)
y = 3 * x**3 - 2 * x**2 + 3 * x -1
print("y", y)

############### Input() function ###########
print("Tell me anything...")
anything = input()
print("Hmm...", anything, "... Really?")
print()
anything = input("Tell me anything...")
print("Hmm...", anything, "...Really?")
print()
anything = float(input("Enter a number: "))
something = anything ** 2.0
print(anything, "to the power of 2 is", something)

############### Input function type casting ########
leg_a = float(input("Input first leg length :"))
leg_b = float(input("Input second leg length :"))
hypo = (leg_a ** 2 + leg_b ** 2) / .5
print("hypotenuse length is", hypo)
############# String ###############################
print("+" + 10 * "-" + "+")
print(("|" + " " * 10 + "|\n") * 3, end="")
print("+" + 10 * "-" + "+")

fnam = input("May I have your first name, please? ")
lnam = input("May I have your last name, please? ")
print("Thank you.")
print("\nYour name is " + fnam + " " + lnam + ".")

leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))
print("Hypotenuse length is " + str((leg_a**2 + leg_b**2) ** .5))
