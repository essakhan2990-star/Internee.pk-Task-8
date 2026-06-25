import pandas as pd

# Sample applicant journey data
data = {
    "Applicant_ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Visited_Homepage": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    "Viewed_Internships": [1, 1, 1, 1, 1, 1, 1, 0, 1, 1],
    "Started_Application": [1, 1, 1, 0, 1, 1, 0, 0, 1, 1],
    "Submitted_Application": [1, 0, 1, 0, 1, 1, 0, 0, 1, 0]
}

df = pd.DataFrame(data)

print("\n=== User Experience Analysis ===")

homepage = df["Visited_Homepage"].sum()
viewed = df["Viewed_Internships"].sum()
started = df["Started_Application"].sum()
submitted = df["Submitted_Application"].sum()

print(f"\nHomepage Visits: {homepage}")
print(f"Viewed Internships: {viewed}")
print(f"Started Applications: {started}")
print(f"Submitted Applications: {submitted}")

# Conversion rates
view_rate = (viewed / homepage) * 100
start_rate = (started / viewed) * 100
submit_rate = (submitted / started) * 100

print("\n=== Conversion Funnel ===")
print(f"Homepage → Internship View: {view_rate:.2f}%")
print(f"View → Application Start: {start_rate:.2f}%")
print(f"Start → Submission: {submit_rate:.2f}%")

# Drop-offs
drop_after_view = viewed - started
drop_after_start = started - submitted

print("\n=== Bottleneck Analysis ===")
print(f"Dropped after viewing internships: {drop_after_view}")
print(f"Dropped before submitting application: {drop_after_start}")

if drop_after_start > drop_after_view:
    print("\nMain Bottleneck: Application form completion stage.")
else:
    print("\nMain Bottleneck: Internship viewing stage.")

print("\nRecommendations:")
print("- Simplify application form.")
print("- Reduce unnecessary fields.")
print("- Improve internship descriptions.")
print("- Add progress indicators during application.")
