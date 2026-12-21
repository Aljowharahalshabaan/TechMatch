"""Find available candidates with the requested skill."""


def matches(profiles, skill, occupied):
    return sorted(student for student, skills in profiles.items()
                  if skill in skills and student not in occupied)
