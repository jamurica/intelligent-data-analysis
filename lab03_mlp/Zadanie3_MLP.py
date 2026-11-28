import numpy as np
import matplotlib.pyplot as plt

# Zbiór treningowy: 4 wzorce binarne, sieć ma KOPIOWAĆ wejścia na wyjścia (z = x)
X = np.eye(4)
Z = np.eye(4)


def sigmoid(s):
    return 1.0 / (1.0 + np.exp(-s))


class MLP:
    """Sieć z Rys. 2.3: 4 wejścia (kopiujące) -> 2 neurony liniowe -> 4 neurony sigmoidalne (+ BIAS)."""

    def __init__(self, bias=True, w_range=(-1.0, 1.0), seed=0):
        rng = np.random.default_rng(seed)
        self.bias = bias
        # Krok 1 Alg. 2.1: losowe wagi z przedziału [w_min, w_max]
        self.W1 = rng.uniform(*w_range, (2, 4))                  # warstwa ukryta: w^(1)_ij, 2x4
        self.W2 = rng.uniform(*w_range, (4, 3 if bias else 2))   # warstwa wyjściowa: w^(2)_ij, 4x3 (ostatnia kolumna = BIAS)

    def hidden(self, x):
        h = self.W1 @ x                                          # (2.1.1) neurony liniowe
        return np.append(h, 1.0) if self.bias else h             # h_3 = 1 to neuron obciążający

    def predict(self, X):
        return np.array([sigmoid(self.W2 @ self.hidden(x)) for x in X])   # (2.1.2), (2.1.3)

    def error(self):
        return 0.5 * np.sum((Z - self.predict(X)) ** 2)          # funkcja błędu E ze wzoru (2.1)

    def train(self, eta=0.5, epochs=10000, mode="online"):
        """mode='online': wagi po każdym wzorcu (Alg. 2.1 stosowany kolejno do wzorców, jak Alg. 3.2 z Lab 1)
           mode='batch' : gradienty sumowane po 4 wzorcach, jedna korekta na epokę (wariant alternatywny)"""
        history = []
        for _ in range(epochs):
            g1, g2 = np.zeros_like(self.W1), np.zeros_like(self.W2)
            for x, z in zip(X, Z):
                h = self.hidden(x)                               # kroki 4-5
                y = sigmoid(self.W2 @ h)                         # krok 6
                d2 = y * (1 - y) * (z - y)                       # krok 7: błędy warstwy wyjściowej (2.1.4)
                d1 = self.W2[:, :2].T @ d2                       # krok 8: propagacja wsteczna (2.1.5), bez wag BIAS-u
                if mode == "online":                             # krok 9: korekta wag (2.1.6a, 2.1.6b)
                    self.W1 += eta * np.outer(d1, x)
                    self.W2 += eta * np.outer(d2, h)
                else:
                    g1 += np.outer(d1, x)
                    g2 += np.outer(d2, h)
            if mode == "batch":
                self.W1 += eta * g1
                self.W2 += eta * g2
            history.append(self.error())
        return history


def n_correct(Y):
    """Liczba wzorców odtworzonych poprawnie: wyjście 'swojego' neuronu > 0.5, a pozostałe < 0.5."""
    return sum(Y[i, i] > 0.5 and np.all(np.delete(Y[i], i) < 0.5) for i in range(4))


def epochs_to(history, limit=0.01):
    below = np.where(np.array(history) < limit)[0]
    return int(below[0]) + 1 if len(below) else None


# ---------------------------------------------------------------------------
# Eksperyment 1: podstawowy trening (z BIAS-em) i wyniki dla 4 wzorców
# ---------------------------------------------------------------------------
print("=== Eksperyment 1: trening z BIAS-em (eta=0.5, 10000 epok) ===")
net = MLP(bias=True, seed=0)
hist_main = net.train(eta=0.5, epochs=10000)
print("Wyjścia sieci y dla wzorców x = e1..e4 (wiersz = wzorzec):")
print(np.round(net.predict(X), 3))
print(f"Końcowy błąd E = {hist_main[-1]:.6f}\n")

# ---------------------------------------------------------------------------
# Eksperyment 2: z BIAS-em vs bez BIAS-u (5 różnych inicjalizacji wag)
# ---------------------------------------------------------------------------
print("=== Eksperyment 2: z BIAS-em vs bez BIAS-u (5 inicjalizacji, eta=0.5, 10000 epok) ===")
curves = {True: [], False: []}
for bias in (True, False):
    for seed in range(5):
        m = MLP(bias=bias, seed=seed)
        curves[bias].append(m.train(eta=0.5, epochs=10000))
        print(f"  BIAS={str(bias):5s} seed={seed}: E = {curves[bias][-1][-1]:.5f}, "
              f"poprawnie odtworzone wzorce: {n_correct(m.predict(X))}/4")
        if seed == 0:  # dla pierwszej inicjalizacji wypisz też wyjścia sieci i kody wzorców (kolumny W1)
            print("    wyjścia y:\n", np.round(m.predict(X), 3))
            print("    kody wzorców (h1, h2):\n", np.round(m.W1.T, 2))

plt.figure(figsize=(8, 5))
for i, c in enumerate(curves[True]):
    plt.semilogy(c, color="tab:blue", alpha=0.7, label="z BIAS-em" if i == 0 else None)
for i, c in enumerate(curves[False]):
    plt.semilogy(c, color="tab:red", alpha=0.7, label="bez BIAS-u" if i == 0 else None)
plt.xlabel("Epoka"); plt.ylabel("Błąd E (skala logarytmiczna)")
plt.title("Krzywe uczenia: z BIAS-em vs bez BIAS-u (5 inicjalizacji wag)")
plt.grid(True, which="both", ls="--", alpha=0.4); plt.legend(); plt.tight_layout()
plt.savefig("wykres_bias_vs_brak_bias.png", dpi=150); plt.close()

# ---------------------------------------------------------------------------
# Eksperyment 3: wpływ kroku uczącego eta oraz wariant online vs batch (szybciej / wolniej)
# ---------------------------------------------------------------------------
print("\n=== Eksperyment 3: wpływ kroku uczącego eta (online, 10000 epok, te same wagi startowe) ===")
plt.figure(figsize=(8, 5))
for eta in (0.05, 0.1, 0.5, 1.0, 2.0):
    h = MLP(bias=True, seed=0).train(eta=eta, epochs=10000)
    plt.semilogy(h, label=f"eta = {eta}")
    print(f"  eta = {eta:4}: E końcowe = {h[-1]:.5f}, epoki do E < 0.01: {epochs_to(h)}")
plt.xlabel("Epoka"); plt.ylabel("Błąd E (skala logarytmiczna)")
plt.title("Wpływ kroku uczącego eta na szybkość treningu")
plt.grid(True, which="both", ls="--", alpha=0.4); plt.legend(); plt.tight_layout()
plt.savefig("wykres_eta.png", dpi=150); plt.close()

print("\n=== Eksperyment 4: online (po każdym wzorcu) vs batch (po całej epoce), eta=0.5 ===")
plt.figure(figsize=(8, 5))
for mode in ("online", "batch"):
    h = MLP(bias=True, seed=0).train(eta=0.5, epochs=10000, mode=mode)
    plt.semilogy(h, label=mode)
    print(f"  {mode:6s}: E końcowe = {h[-1]:.5f}, epoki do E < 0.01: {epochs_to(h)}")
plt.xlabel("Epoka"); plt.ylabel("Błąd E (skala logarytmiczna)")
plt.title("Online vs batch")
plt.grid(True, which="both", ls="--", alpha=0.4); plt.legend(); plt.tight_layout()
plt.savefig("wykres_online_vs_batch.png", dpi=150); plt.close()

# ---------------------------------------------------------------------------
# Wykres: przestrzeń wyjść warstwy ukrytej (2D) i proste decyzyjne neuronów wyjściowych
# (pomaga zinterpretować rolę BIAS-u: prosta a*h + c = 0, BIAS = c przesuwa prostą od początku układu)
# ---------------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(11, 5))
for ax, bias in zip(axes, (True, False)):
    m = MLP(bias=bias, seed=0)
    m.train(eta=0.5, epochs=10000)
    H = np.array([m.W1 @ x for x in X])                          # punkty (h1, h2) dla 4 wzorców
    lim = np.abs(H).max() * 1.5
    ax.scatter(H[:, 0], H[:, 1], c="k", zorder=3)
    for i, p in enumerate(H):
        ax.annotate(f"wzorzec {i + 1}", p, textcoords="offset points", xytext=(5, 5))
        a = m.W2[i, :2]
        c = m.W2[i, 2] if bias else 0.0
        p0 = -c * a / (a @ a)                                    # prosta a·h + c = 0 (sieć: s_i = 0, czyli y_i = 0.5)
        d = np.array([-a[1], a[0]]) / np.linalg.norm(a)
        t = np.array([-3 * lim, 3 * lim])
        ax.plot(p0[0] + t * d[0], p0[1] + t * d[1], label=f"neuron wyjściowy {i + 1}")
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    ax.axhline(0, color="gray", lw=0.5); ax.axvline(0, color="gray", lw=0.5)
    ax.set_title(("z BIAS-em" if bias else "bez BIAS-u") + f" (E = {m.error():.3f})")
    ax.set_xlabel("h1"); ax.set_ylabel("h2")
axes[0].legend(fontsize=8)
plt.suptitle("Warstwa ukryta: 4 wzorce w 2D i granice decyzyjne neuronów wyjściowych (y = 0.5)")
plt.tight_layout()
plt.savefig("wykres_przestrzen_ukryta.png", dpi=150); plt.close()
print("\nZapisano wykresy: wykres_bias_vs_brak_bias.png, wykres_eta.png, wykres_online_vs_batch.png, wykres_przestrzen_ukryta.png")
