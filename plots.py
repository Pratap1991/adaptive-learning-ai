import matplotlib.pyplot as plt

# -----------------------------
# FIGURE 2: Accuracy Comparison
# -----------------------------
systems = ["Traditional Learning", "Adaptive AI Learning"]
pre_test = [46.8, 47.1]
post_test = [61.2, 78.6]

x = range(len(systems))

plt.figure()
plt.bar(x, pre_test)
plt.bar(x, post_test, bottom=pre_test)
plt.xticks(x, systems, rotation=10)
plt.ylabel("Accuracy (%)")
plt.title("Pre-Test vs Post-Test Accuracy Comparison")
plt.legend(["Pre-Test", "Post-Test"])
plt.tight_layout()
plt.savefig("fig_accuracy_comparison.png", dpi=300)
plt.close()

# -----------------------------
# FIGURE 3: Learning Gain
# -----------------------------
learning_gain = [0.27, 0.59]

plt.figure()
plt.bar(systems, learning_gain)
plt.ylabel("Normalized Learning Gain")
plt.title("Learning Gain Comparison")
plt.tight_layout()
plt.savefig("fig_learning_gain.png", dpi=300)
plt.close()

# -----------------------------
# FIGURE 4: Time to Mastery
# -----------------------------
time_to_mastery = [4.8, 2.9]

plt.figure()
plt.bar(systems, time_to_mastery)
plt.ylabel("Time (Hours)")
plt.title("Average Time-to-Mastery")
plt.tight_layout()
plt.savefig("fig_time_to_mastery.png", dpi=300)
plt.close()

# -----------------------------
# FIGURE 5: Learning Progression
# -----------------------------
sessions = [1, 2, 3, 4, 5]
traditional_progress = [48, 52, 56, 59, 61]
adaptive_progress = [49, 61, 70, 76, 79]

plt.figure()
plt.plot(sessions, traditional_progress, marker='o')
plt.plot(sessions, adaptive_progress, marker='o')
plt.xlabel("Learning Session")
plt.ylabel("Accuracy (%)")
plt.title("Learning Progression Across Sessions")
plt.legend(["Traditional Learning", "Adaptive AI Learning"])
plt.grid(True)
plt.tight_layout()
plt.savefig("fig_learning_progression.png", dpi=300)
plt.close()

# -----------------------------
# FIGURE 6: Engagement Metrics
# -----------------------------
metrics = ["Completion Rate", "Re-engagement Rate", "Avg Session Duration"]
traditional_engagement = [62, 49, 18]
adaptive_engagement = [85, 78, 32]

x = range(len(metrics))

plt.figure()
plt.bar(x, traditional_engagement)
plt.bar(x, adaptive_engagement, bottom=traditional_engagement)
plt.xticks(x, metrics, rotation=15)
plt.ylabel("Value")
plt.title("Learner Engagement Metrics")
plt.legend(["Traditional Learning", "Adaptive AI Learning"])
plt.tight_layout()
plt.savefig("fig_engagement_metrics.png", dpi=300)
plt.close()

print("✅ All figures generated successfully!")
