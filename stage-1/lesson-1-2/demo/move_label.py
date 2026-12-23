"""A label moves. A version never changes."""
shelf = {1: "trained in January, F1 0.41", 2: "trained in March, F1 0.46"}
label = {"champion": 1}


def app():
    return f"the app loads 'champion' and gets version {label['champion']} ({shelf[label['champion']]})"


print(app())
label["champion"] = 2
print(app())
