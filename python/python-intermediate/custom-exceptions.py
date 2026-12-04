class InvalidAgeError(Exception):
    pass

# Note: class InvalidAgeError(Exception) creates a custom exception.
#  Exception is the base class for ordinary user-defined exceptions.
# pass means we aren't adding any extra functionality to the class yet.
# def register_student(name, age):

#     if age < 18:

#         raise InvalidAgeError(
#             "Student age must be 18 or above"
#         )

#     return {
#         "name": name,
#         "age": age
#     }


# try:

#     student = register_student("Rahul", 16)

#     print(student)

# except InvalidAgeError as error:

#     print("Registration failed:", error)


# Note : that most application exceptions inherit from Exception, whereas BaseException also includes special exceptions such as KeyboardInterrupt and SystemExit.


class InvalidAgeError(Exception):
    pass


class InvalidEmailError(Exception):
    pass


def register_student():

    try:

        name = input("Enter student name: ").strip()

        email = input("Enter email: ").strip()

        age = int(input("Enter age: "))


        if not name:

            raise ValueError("Name cannot be empty")


        if "@" not in email:

            raise InvalidEmailError("Invalid email address")


        if age < 1 or age > 120:

            raise InvalidAgeError(
                "Age must be between 1 and 120"
            )


    except ValueError as error:

        print("Input error:", error)

        return


    except InvalidEmailError as error:

        print("Email error:", error)

        return


    except InvalidAgeError as error:

        print("Age error:", error)

        return


    else:

        print("\nStudent registered successfully!")

        print("Name:", name)
        print("Email:", email)
        print("Age:", age)


    finally:

        print("\nRegistration process completed.")


register_student()
