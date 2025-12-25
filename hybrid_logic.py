
def final_decision(probs, itching, pain, duration, spread):
    acne = probs["Acne"]
    eczema = probs["Eczema"]

    if itching == "Yes" and eczema > 0.3:
        return {"condition":"Eczema","confidence":int(eczema*100+20),
                "advice":"Skin inflammation detected. Consult dermatologist."}

    return {"condition":"Acne","confidence":int(acne*100+15),
            "advice":"Maintain hygiene. Consult dermatologist if severe."}
