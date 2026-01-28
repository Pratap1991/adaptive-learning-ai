def recommend_next_topic(profile, course_topics):
    if profile["weak"]:
        return profile["weak"][0]
    return course_topics[0]
