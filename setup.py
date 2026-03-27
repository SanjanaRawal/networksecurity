'''
The setup.py file is an essential part of 
packaging and distributing python projects. 
It is used by setuptools (distutils in older versions) 
to define the configuration of our project such as 
metadata, dependencies and many more.
'''

#find packages scan through all the folders 
#and will consider folder having __init__.py file as a package
#setup is responsible for providing all information regarding project
from setuptools import find_packages, setup
from typing import List

#Whenever creating a python project package,
#it is necessary to install all the requirements 
# i.e. all the packages present inside requirements.txt
def get_requirements()-> List[str] :
    '''
    This function returns list of requirements
    '''
    try : 
        requirement_lst : List[str] = []
        with open("requirements.txt", "r") as file :
            #Read lines from file
            lines = file.readlines()
            #Process each line
            for line in lines :
                requirement = line.strip() #removing extra spaces 
                #ignore empty lines and -e . 
                # -e . is responsible for triggering setup.py file 
                #i.e. automatically building all the packages
                # -e . file refers to the setup.py file
                if requirement and requirement!="-e ." : 
                    requirement_lst.append(requirement)
    except FileNotFoundError : 
        print("'requirements.txt' file not found")
    return requirement_lst

setup(
    name= "NetworkSecurity", 
    version= "0.0.1",
    author= "Sanjana Rawal",
    author_email= "sanjana.rawal2006@gmail.com",
    packages= find_packages(),
    install_requires= get_requirements()
)