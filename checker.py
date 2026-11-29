from pyscript import document,display

non_metals = {"Date Created": ('November', 18, 2026)}

# function to search your planet
def Search_Element(e):
    # Get the Input from HTML

    elements_1 = document.getElementById("elementz").value
    # retrieve info from the dictionary

    result = non_metals.get(elements_1, ('Non-Metal Element not found', "-", "-"))
    # display the result in HTML
    document.getElementById("code").innerText = elements_1
    document.getElementById("name").innerText = result[0]
    document.getElementById("number").innerText = result[1]
    document.getElementById("mass").innerText = result[2]
