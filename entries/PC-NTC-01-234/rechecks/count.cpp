// Exact counts for OEIS A397607. Build with a C++17-capable compiler.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

// odd_composite[d] records whether 2*d+1 is composite (1 is also marked).
static std::vector<bool> odd_composites(int half_limit) {
    std::vector<bool> composite(half_limit + 1);
    composite[0] = true;
    for (int d = 1; ; ++d) {
        int prime = 2*d + 1;
        long long square_index = (1LL*prime*prime-1)/2;
        if (square_index > half_limit) break;
        if (composite[d]) continue;
        for (int j = static_cast<int>(square_index); j <= half_limit; j += prime)
            composite[j] = true;
    }
    return composite;
}

// The smallest prime factor of every odd composite m <= limit; 0 for primes.
static std::vector<uint16_t> odd_factors(int limit) {
    std::vector<uint16_t> factor(limit/2+1, 0);
    for (int prime = 3; prime*prime <= limit; prime += 2) {
        if (factor[prime/2] != 0) continue;
        for (int j = prime*prime; j <= limit; j += 2*prime)
            if (factor[j/2] == 0) factor[j/2] = static_cast<uint16_t>(prime);
    }
    return factor;
}

static bool belongs(int m, const std::vector<bool>& composite,
                    const std::vector<uint16_t>& factor, std::vector<int>& divisors) {
    if (m == 1) return false;  // p = 3 and den(B_1) = 2
    divisors.clear();
    divisors.push_back(1);
    int remaining = m;
    while (remaining > 1) {
        int prime = remaining % 2 == 0 ? 2 : factor[remaining/2];
        if (prime == 0) prime = remaining;
        int power = 1;
        const std::size_t old_size = divisors.size();
        do {
            remaining /= prime;
            power *= prime;
            for (std::size_t i = 0; i < old_size; ++i)
                divisors.push_back(divisors[i]*power);
        } while (remaining % prime == 0);
    }
    int common_multiple = 1;
    for (int d : divisors) {
        if (d == m || composite[d]) continue;
        common_multiple = std::lcm(common_multiple, d); // always divides m
        if (common_multiple == m) return true;
    }
    return false;
}

int main(int argc, char** argv) {
    // Bounds are checked by reaching the requested rank in the sieve.
    const std::array<int, 7> ceilings{40, 600, 8100, 105000, 1300000, 15500000, 180000000};
    if (argc != 2 && argc != 3) {
        std::cerr << "Usage: count k [first_terms_file], 1 <= k <= 7; or count all\n";
        return 2;
    }
    const bool complete_table = std::string(argv[1]) == "all";
    int k = complete_table ? 7 : std::stoi(argv[1]);
    if (k < 1 || k > static_cast<int>(ceilings.size())) return 2;
    int target = 1;
    for (int j = 0; j < k; ++j) target *= 10;
    const int p_limit = complete_table ? 1000000000 : ceilings[k-1];
    const int last_m = (p_limit-1)/2;
    const auto composite = odd_composites(last_m);
    const auto factor = odd_factors(last_m);
    std::vector<int> divisors;
    divisors.reserve(256);
    std::ofstream terms;
    if (argc == 3) {
        terms.open(argv[2]);
        if (!terms) throw std::runtime_error("Could not open first-terms output.");
    }
    int rank = 0, count = 0, next_rank = 10, next_bound = 10;
    for (int m = 1; m <= last_m && (complete_table || rank < target); ++m) {
        int p = 2*m+1;
        if (p > next_bound) {
            std::cout << "bound " << next_bound << ' ' << count << '\n';
            next_bound *= 10;
        }
        if (composite[m]) continue;
        ++rank;
        if (belongs(m, composite, factor, divisors)) {
            ++count;
            if (terms.is_open() && count <= 10000) terms << count << ' ' << p << '\n';
        }
        if (rank == next_rank) {
            std::cout << "rank " << rank << ' ' << p << ' ' << count << '\n';
            next_rank *= 10;
        }
    }
    if (complete_table) std::cout << "bound " << p_limit << ' ' << count << '\n';
    return rank >= target ? 0 : 1;
}
