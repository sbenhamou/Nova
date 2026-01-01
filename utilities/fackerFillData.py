from faker import Faker

fake_data = Faker('en_US')
fake_data_il = Faker('he_IL')

def get_lastname_facker():
    lastname = fake_data.last_name()
    print(lastname)
    return lastname


def get_firstname_facker():
    firstname = fake_data.first_name()
    print(firstname)
    return firstname

def get_email_facker():
    mail = fake_data.email()
    print(mail)
    return mail

def get_phone_facker():
    phone = fake_data_il.phone_number()
    print(phone)
    return phone
