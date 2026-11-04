'''

Raymond Nault
Chapter 8: Functions

'''

# function to make a large t-shirt with size and text

def make_tshirt(size = 'large', text_of_shirt = 'I Love Python!'):
    print(f'The size of the shirt is {size} and the text on the shirt is {text_of_shirt}')

make_tshirt()
make_tshirt('medium')
make_tshirt('small', 'Hello World!')
make_tshirt('large', 'Python Rocks!')