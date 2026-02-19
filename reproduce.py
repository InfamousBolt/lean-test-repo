from lean_dojo import LeanGitRepo, trace

repo = LeanGitRepo(
    "https://github.com/leanprover-community/mathlib4",
    "2b29e73438e240a427bcecc7c0fe19306beb1310"  # Lean v4.8.0 commit
)

print("Starting trace... this will trigger ExtractData.lean compilation")
traced_repo = trace(repo)
print("Done!")
