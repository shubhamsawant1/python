# Rather than putting True or False directly in our code, we usually get boolean values from boolean operators. These are operators that answer yes/no questions. We'll go through some of these operators below.

def can_run_for_president(age):
    """can someone of the given age run for president in the us? """
    return age >= 35


print("can a 19-year-old run for president? ",can_run_for_president(19))


def can_run_for_vote(age):
   """ can someone of given age vote in the India?
   """
   return age >= 18


print("can a 17 years old vote in India? ", can_run_for_vote(17))
print("can a 21 years old vote in India? ", can_run_for_vote(21))