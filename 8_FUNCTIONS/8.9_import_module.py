import Module
Module.m_pizza("small","paratha","alu","tamatar")
# Here we import entire module but what if we have so many function in module and we dont want them
# here concept of from comes
from Module import m_pizza
m_pizza("small","paratha","alu","tamatar")
# Here we dont need to include filename

# we also denote them
from Module import m_pizza as m_p
m_p("small","paratha","alu","tamatar")

# we can also denote file name
import Module as m
m.m_pizza("small","paratha","alu","tamatar")

# If we want to import all function
from Module import *
m_pizza("small","paratha","alu","tamatar")