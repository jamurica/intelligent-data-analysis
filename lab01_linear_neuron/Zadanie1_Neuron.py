import numpy as np
import matplotlib.pyplot as plt

class LinearNeuron:
    def __init__(self, num_inputs, learning_rate=0.01, epochs=1000):
        self.num_inputs = num_inputs
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.weights = None
        self.mse_history = [] # UROZMAICENIE: Śledzenie historii błędu

    def initialize_weights(self, w_min=-1.0, w_max=1.0):
        self.weights = np.random.uniform(w_min, w_max, self.num_inputs)

    def train(self, X, z):
        M = len(z)
        self.mse_history = [] # Reset historii dla każdego nowego treningu
        
        for k in range(self.epochs):
            for mu in range(M): 
                x_mu = X[mu]
                z_mu = z[mu]
                y = np.dot(self.weights, x_mu)
                self.weights = self.weights + self.learning_rate * (z_mu - y) * x_mu
            
            # Po przejściu przez wszystkie wzorce w epoce, obliczamy i zapisujemy błąd
            predictions = self.predict(X)
            mse = np.mean((z - predictions)**2)
            self.mse_history.append(mse)
                
    def predict(self, X):
        return np.dot(X, self.weights)

def run_experiment(N, M, num_runs=5, seed=42):
    print(f"\n--- Eksperyment dla N={N} (wag/wejść), M={M} (wzorców) ---")
    
    # UROZMAICENIE: Ustawienie ziarna losowości dla powtarzalności wyników!
    np.random.seed(seed)
    
    X_train = np.random.uniform(-10, 10, (M, N))
    true_weights = np.random.uniform(-5, 5, N)
    z_train = np.dot(X_train, true_weights)
    
    if N < M:
        z_train += np.random.normal(0, 1.0, M)

    # Przygotowanie płótna pod wykres dla danego przypadku
    plt.figure(figsize=(10, 6))

    for run in range(num_runs):
        print(f"\nWykonanie {run + 1}:")
        
        neuron = LinearNeuron(num_inputs=N, learning_rate=0.001, epochs=5000)
        neuron.initialize_weights(-2.0, 2.0)
        
        initial_weights = neuron.weights.copy()
        neuron.train(X_train, z_train)
        final_weights = neuron.weights
        
        mse = neuron.mse_history[-1] # Pobranie ostatniego zapisanego błędu
        
        print(f"  Wagi początkowe: {np.round(initial_weights, 4)}")
        print(f"  Wagi końcowe:    {np.round(final_weights, 4)}")
        print(f"  Błąd (MSE):      {mse:.6f}")
        
        # UROZMAICENIE: Rysowanie krzywej uczenia dla tego wykonania
        plt.plot(neuron.mse_history, label=f'Wykonanie {run+1}')

    # Stylizowanie i zapis wykresu (Skala logarytmiczna robi świetne wrażenie)
    plt.title(f'Krzywa uczenia regułą delta - Przypadek N={N}, M={M}')
    plt.xlabel('Epoka')
    plt.ylabel('Błąd średniokwadratowy (MSE) - Skala Logarytmiczna')
    plt.yscale('log') 
    plt.legend()
    plt.grid(True, which="both", ls="--", alpha=0.5)
    
    # Zapis wykresu do pliku w folderze ze skryptem
    filename = f'wykres_N{N}_M{M}.png'
    plt.savefig(filename)
    print(f"\n[!] Wygenerowano i zapisano wykres do pliku: {filename}")
    plt.close()

# Uruchomienie eksperymentów 
# Używamy różnych seedów dla różnych eksperymentów, aby zestawy danych się od siebie różniły
run_experiment(N=2, M=5, num_runs=5, seed=10) # N < M
run_experiment(N=3, M=3, num_runs=5, seed=20) # N = M
run_experiment(N=5, M=2, num_runs=5, seed=30) # N > M