def welcome(name, loud=False):
    if loud:
        print('WELCOME, %s!' % name.upper())
    else:
        print('Welcome, %s' % name)
welcome('Jane')
welcome('John', loud = True)