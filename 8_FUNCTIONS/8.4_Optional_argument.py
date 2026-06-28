""" Assume someone name is krishna mourya so it consist firstname and lastname
 and what is someone name is deepak kumar mourya that name contain firstname
 lastname and middle name"""
# so we have to keep an optional argument which is middle name
def name(f_name,l_name,m_name=""):
    if m_name:
        print(f_name,m_name,l_name)
    else :
        print(f_name,l_name)

name("krishna","mourya")
name("deepak","mourya","kumar")