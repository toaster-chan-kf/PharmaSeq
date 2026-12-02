#Drug interpretation and metabolizer predictions

ALLELE_FUNCTION = {
    "*1": 1.0,
    "*2": 1.0,
    "*3": 0.0,
    "*4": 0.0,
    "*5": 0.0,
    "*6": 0.0,
    "*10": 0.25,
    "*17": 0.5,
    "*41": 0.5
}

def calculate_activity(allele1, allele2):
    if allele1 not in ALLELE_FUNCTION:
        raise ValueError(f"Unknown allele: {allele1}")

    if allele2 not in ALLELE_FUNCTION:
        raise ValueError(f"Unknown allele: {allele2}")

    score1 = ALLELE_FUNCTION[allele1]
    score2 = ALLELE_FUNCTION[allele2]

    total_score = score1 + score2

    return total_score

def predict_phenotype(activity_score):
    if activity_score == 0:
        return "Poor Metabolizer"
    elif activity_score < 1.25:
        return "Intermediate Metabolizer"
    elif activity_score <= 2.25:
        return "Normal Metabolizer"

    else:
        return "Ultrarapid Metabolizer"

def analyze_patients(allele1, allele2):

    score = calculate_activity(allele1, allele2)

    phenotype = predict_phenotype(score)

    print("\nCYP2D6 PHARMACOGENOMICS REPORT")
    print("=" * 40)

    print(f"Allele 1: {allele1}")
    print(f"Allele 2: {allele2}")

    print(f"Activity Score: {score}")

    print(f"Predicted Phenotype: {phenotype}")

    print("=" * 40)

#Test Patient 
analyze_patients("*1","*4")

#CYP2D6 drugs

CYP2D6_DRUGS = {

    "codeine": {
        "pathway": "Codeine -> Morphine",
        "role": "Prodrug activiation",
        "poor": "Reduced morphine formation",
        "intermediate": "Potentially reduced morphine formulation",
        "normal": "Expected morphine formation",
        "ultrarapid": "Potentially excessive morphine formation"
    },

    "atomoxetine": {
        "pathway": "Atomoxetine -> 4-hydroxyatomoxetine",
        "role": "Drug metabolism",
        "poor": "Higher atomoxetine exposure",
        "intermediate": "Potentially increased exposure",
        "normal": "Expected metabolism",
        "ultrarapid": "Potentially lower exposure"
    },

    "metoprolol": {
        "pathway": "Metoprolol -> Metoprolol Acid"
    }
}
    