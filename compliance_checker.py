# compliance_checker.py

# 1. DEFINE ZONING RULES (Your architectural expertise, stored as data)
ZONING_RULES = {
    "max_height": 70,       # feet
    "min_front_setback": 20, # feet
    "max_lot_coverage": 60  # percent
}

# 2. COLLECT USER INPUT (The proposed design metrics)
print("\n--- Code Compliance Checker ---")

try:
    proposed_height = float(input(f"Enter proposed building height (ft): "))
    proposed_setback = float(input(f"Enter proposed front setback (ft): "))
    proposed_coverage = float(input(f"Enter proposed lot coverage (%): "))
    
except ValueError:
    print("ERROR: Invalid input. Please enter numbers only. Exiting script.")
    exit()


# 3. ANALYSIS LOGIC
compliance_report = []

# Check 1: Maximum Height
if proposed_height > ZONING_RULES["max_height"]:
    status = f"VIOLATION: Proposed height ({proposed_height} ft) exceeds the maximum allowed limit ({ZONING_RULES['max_height']} ft)."
    compliance_report.append(status)
else:
    compliance_report.append(f"PASS: Proposed height ({proposed_height} ft) is compliant.")

# Check 2: Minimum Front Setback
if proposed_setback < ZONING_RULES["min_front_setback"]:
    status = f"VIOLATION: Proposed setback ({proposed_setback} ft) is less than the minimum required setback ({ZONING_RULES['min_front_setback']} ft)."
    compliance_report.append(status)
else:
    compliance_report.append(f"PASS: Proposed setback ({proposed_setback} ft) is compliant.")

# Check 3: Maximum Lot Coverage
if proposed_coverage > ZONING_RULES["max_lot_coverage"]:
    status = f"VIOLATION: Proposed coverage ({proposed_coverage}%) exceeds the maximum allowed coverage ({ZONING_RULES['max_lot_coverage']}%)."
    compliance_report.append(status)
else:
    compliance_report.append(f"PASS: Proposed coverage ({proposed_coverage}%) is compliant.")


# 4. REPORT GENERATION
# Determine overall status
overall_status = "PASSED ALL COMPLIANCE CHECKS."
# Check the list of findings for the word "VIOLATION" to set the status
if "VIOLATION" in "".join(compliance_report):
    overall_status = "FAILED ONE OR MORE COMPLIANCE CHECKS."

# Format the final report content
report_title = f"\n--- CODE COMPLIANCE ANALYSIS REPORT ---\n"
report_summary = f"OVERALL STATUS: {overall_status}\n\n"

final_report = report_title + report_summary + "\n".join(compliance_report)

# Print to screen and save to file
print(final_report)

with open('compliance_report.txt', 'w') as f:
    f.write(final_report)

print("\nReport saved successfully as compliance_report.txt")
