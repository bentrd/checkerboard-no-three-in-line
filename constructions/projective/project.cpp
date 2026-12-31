#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
constexpr int K = 29, N = 28;
using Line = vector<int>;
using Frame = vector<Line>;
using Classes = map<Line, vector<Frame>>;
using ll = long long;
Classes frames(int h, int g, const Line &D) {
  Classes groups;
  for (int length = 1; length <= 27; ++length) {
    int lim = 0;
    for (int q : D)
      lim += 1 + (abs(q) / gcd(q, g) * length <= 27);
    if (lim < K)
      break;
    for (int b = 0; b * 2 <= length; ++b) {
      int a = length - b;
      if (gcd(a, b) != 1)
        continue;
      int j = 0;
      while ((1 + b * j) % a != 0)
        ++j;
      int l = (1 + b * j) / a;
      for (int flip = 0; flip < 2; ++flip) {
        map<int, Line> level;
        for (int x = 0; x < N; ++x)
          for (int y = x % 2; y < N; y += 2) {
            int u = (x + y) / 2, v = (x - y) / 2;
            if (flip)
              swap(u, v);
            level[a * u + b * v].push_back(j * u + l * v);
          }
        for (int off = -h - level.rbegin()->first;
             off <= h - level.begin()->first; ++off) {
          vector<const Line *> lines;
          int total = 0;
          for (int q : D) {
            auto it = level.find(q - off);
            lines.push_back(it == level.end() ? nullptr : &it->second);
            if (lines.back())
              total += min(2, (int)lines.back()->size());
          }
          if (total < K)
            continue;
          for (int s = 0; s < h / g; ++s) {
            Frame frame(D.size());
            Line caps;
            int count = 0;
            for (int i = 0; i < (int)D.size(); ++i) {
              if (lines[i])
                for (int z : *lines[i])
                  if (g * (z + s) % D[i] == 0)
                    frame[i].push_back(z + s);
              caps.push_back(min(2, (int)frame[i].size()));
              count += caps.back();
            }
            if (count >= K)
              groups[caps].push_back(move(frame));
          }
        }
      }
    }
  }
  return groups;
}
struct Exclude {
  using Point = pair<int, int>;
  vector<Line> avail;
  Line labels, tail;
  vector<Point> path;
  ll visits = 0;
  bool choose(int index, int taken, int start) {
    ++visits;
    int need = K - path.size();
    if (!need)
      return true;
    if (index == (int)labels.size())
      return false;
    auto &z = avail[index];
    int rem = need - tail[index + 1];
    if (rem > min(2 - taken, (int)z.size() - start))
      return false;
    if (taken < 2)
      for (int j = start; j < (int)z.size() && (int)z.size() - j >= rem; ++j) {
        Point p(labels[index], z[j]);
        bool good = true;
        for (int a = 0; good && a < (int)path.size(); a++)
          for (int b = 0; b < a; ++b) {
            auto [x, y] = path[a];
            auto [u, v] = path[b];
            if ((p.first - x) * (v - y) == (p.second - y) * (u - x)) {
              good = false;
              break;
            }
          }
        if (!good)
          continue;
        path.push_back(p);
        if (choose(index, taken + 1, j + 1))
          return true;
        path.pop_back();
      }
    return rem <= 0 && choose(index + 1, 0, 0);
  }
  bool exists(const Frame &X, const Frame &Y, int sig, int g, const Line &P,
              const Line &R, int I, int T) {
    avail.clear();
    labels.clear();
    vector<pair<int, int>> rows;
    for (int m = 0; m < (int)P.size(); m++) {
      int c = 0;
      for (int x : X[m])
        if (find(Y[m].begin(), Y[m].end(), sig * g * x / P[m] + R[m] * I - T) !=
            Y[m].end())
          ++c;
      if (c)
        rows.emplace_back(c, m);
    }
    sort(rows.begin(), rows.end());
    tail.assign(rows.size() + 1, 0);
    for (auto [cnt, i] : rows) {
      labels.push_back(P[i]);
      avail.emplace_back();
      for (int x : X[i])
        if (find(Y[i].begin(), Y[i].end(), sig * g * x / P[i] + R[i] * I - T) !=
            Y[i].end())
          avail.back().push_back(x);
    }
    for (int j = rows.size() - 1; j >= 0; --j)
      tail[j] = tail[j + 1] + min(2, rows[j].first);
    return choose(0, 0, 0);
  }
};

void solve(int h, int g) {
  Line P, R;
  for (int d = -h; d <= h; ++d)
    if (d && h % d == 0) {
      P.push_back(d);
      R.push_back(h / d);
    }
  auto left = frames(h, g, P), right = frames(h, h / g, R);
  Exclude ex;
  ll joint = 0, probes = 0, kept = 0;
  int most = 0;
  for (const auto &[A, F] : left)
    for (const auto &[B, G] : right) {
      int potential = 0;
      Line common;
      for (int i = 0; i < (int)P.size(); ++i)
        if (A[i] && B[i]) {
          potential += min(A[i], B[i]);
          common.push_back(i);
        }
      if (potential < K)
        continue;
      const int l = potential - K + 2;
      for (const Frame &X : F)
        for (const Frame &Y : G) {
          ++joint;
          auto cost = [&](int i) { return X[i].size() * Y[i].size(); };
          auto C = common;
          assert(l <= (int)C.size());
          sort(C.begin(), C.end(), [&](int i, int j) {
            return make_pair(cost(i), i) < make_pair(cost(j), j);
          });
          for (int sig : {-1, 1}) {
            for (int k = 0; k < l; ++k)
              for (int m = k + 1; m < l; ++m) {
                int i = C[k], j = C[m];
                for (int x : X[i])
                  for (int y : Y[i])
                    for (int u : X[j])
                      for (int v : Y[j]) {
                        int a = y - sig * g * x / P[i],
                            b = v - sig * g * u / P[j];
                        if ((a - b) % (R[i] - R[j]))
                          continue;
                        int I = (a - b) / (R[i] - R[j]);
                        int T = R[i] * I - a;
                        if (T % g)
                          continue;
                        ++probes;
                        int sum = potential;
                        for (int e : C) {
                          int c = 0;
                          for (int xx : X[e]) {
                            int yy = sig * g * xx / P[e] + R[e] * I - T;
                            if (find(Y[e].begin(), Y[e].end(), yy) !=
                                Y[e].end())
                              if (++c == 2)
                                break;
                          }
                          sum -= min(A[e], B[e]) - c;
                          if (sum < K)
                            break;
                        }
                        if (sum >= K) {
                          ++kept;
                          most = max(most, sum);
                          if (ex.exists(X, Y, sig, g, P, R, I, T)) {
                            cerr << "WITNESS " << h << " " << g << " " << I
                                 << " " << T << " " << sig << endl;
                            for (auto [x, y] : ex.path)
                              cerr << x << " " << y << endl;
                            exit(42);
                          }
                        }
                      }
              }
          }
        }
    }
  cout << h << " " << g << " " << left.size() << " " << right.size() << " "
       << joint << " " << probes << " " << kept << " " << most << ' '
       << ex.visits << endl;
}
int main() {
  solve(24, 1);
  solve(24, 2);
  solve(24, 3);
  solve(24, 4);
  solve(48, 4);
}
