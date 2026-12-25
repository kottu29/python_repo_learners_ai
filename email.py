from typing import Union

def email(name: str, student_class: str=3) -> Union[str, None]:

    if type(name )== str :

        return f"thank you {name}"

    return None

email1=email('Alice')
print(email1)