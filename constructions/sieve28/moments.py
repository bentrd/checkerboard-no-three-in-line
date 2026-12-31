"""Reproduce the exact moment exclusions and combine with the separate twelve.py result."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from replay import compile_cpp


def read_rows(path):
    return [tuple(map(int, row.split())) for row in path.read_text().splitlines()]


def vacancy_moment(row):
    # A full board of line slots would give 2 per coordinate on each axis.
    u = [2*i-27 for i in range(28)]
    v = [2*i-26 for i in range(27)]
    return 4*sum(x*x for x in u) - 2*sum(c*x*x for c, x in zip(row[1:], u+v))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--fast', action='store_true', help='use AVX-512 instructions')
    parser.add_argument('--records-only', action='store_true', help='check the index list without replay')
    parser.add_argument('--smoke', action='store_true', help='replay 32 small instances')
    parser.add_argument('--emit', action='store_true', help='write remaining IDs to stdout')
    parser.add_argument('--combined', action='store_true',
                        help='also include the custom price and corner exclusions')
    parser.add_argument('--all-prices', action='store_true',
                        help='include --combined, complete-margin and shared exclusions (AVX-512 for full replay)')
    args = parser.parse_args()
    if args.all_prices:
        args.combined = True
    if args.smoke and (args.records_only or args.emit or args.combined):
        parser.error('use --smoke separately')
    ledger = read_rows(here/'moment_records.txt')
    indices = [i for i, a, b in ledger]
    assert len(indices) == len(set(indices))
    assert all(0 <= i < 74047 and 0 <= a <= b for i, a, b in ledger)
    twelve = {row[0] for row in read_rows(here/'records.txt')}
    assert twelve == {25290, 25442, 33128, 58580}
    assert not set(indices) & twelve
    options = ['-march=native', '-DVECTORIZED'] if args.fast else []
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        profiles = tmp/'survivors'
        with profiles.open('w') as f:
            subprocess.run([sys.executable, here/'check.py', '--emit'], stdout=f, check=True)
        rows = read_rows(profiles)
        assert len(rows) == 74047 and all(len(row) == 56 for row in rows)
        assert {i for i, r in enumerate(rows) if r[1:].count(1) >= 12} == twelve
        if not args.records_only:
            subset = ledger
            if args.smoke:
                short = sorted(ledger, key=lambda a: a[2])
                subset = short[:16] + [r for r in short if r[2] >= 10000][:16]
                assert len(subset) == 32
            exe = compile_cpp(tmp, 'sieve28/moment', options)
            request, actual = tmp/'ids', tmp/'actual'
            request.write_text(''.join(f'{i}\n' for i, a, b in subset))
            with profiles.open() as f, actual.open('w') as out:
                subprocess.run([exe, request], cwd=here, stdin=f, stdout=out, check=True)
            assert read_rows(actual) == subset
            if args.smoke:
                print('Sample matched. A full replay is needed to certify the exclusions.')
                return
        else:
            print('Reading claims only. No moment search rerun.', file=sys.stderr)
        remaining = set(range(74047)) - set(indices) - twelve
        if args.combined:
            more = read_rows(here/'new_records.txt')
            extra = {i for i, a, b in more}
            assert len(extra) == len(more) and extra <= remaining
            assert all(0 <= a <= b for _, a, b in more)
            if not args.records_only:
                cmd = [sys.executable, '-B', here/'margin_replay.py']
                if args.fast:
                    cmd.append('--fast')
                subprocess.run(cmd, check=True, stdout=sys.stderr)
            remaining -= extra
            # x+y is 0 or 54 only at a single site.
            corners = {i for i in remaining if max(rows[i][1], rows[i][28]) > 1}
            remaining -= corners
            counts = [[0]*4 for _ in range(4)]
            for i in remaining:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                assert 18 <= a <= 21 and 18 <= b <= 21
                counts[a-18][b-18] += 1
            assert counts == [[0, 0, 59, 126], [0, 419, 4823, 3765],
                              [68, 4085, 20444, 9391], [182, 4286, 11287, 3292]]
            print(f'Also excluded {len(extra)} by custom prices and {len(corners)} '
                  'by corner capacity.', file=sys.stderr)
        if args.all_prices:
            aux = here.parent/'alternative28'
            prices = read_rows(aux/'records.txt')
            ids = {i for i,*_ in prices}
            assert len(ids) == len(prices) == 57 and ids <= remaining
            if not args.records_only:
                cmd = [sys.executable, '-B', aux/'replay.py']
                if args.fast:
                    cmd.append('--fast')
                subprocess.run(cmd, check=True, stdout=sys.stderr)
            remaining -= ids
            for i in ids:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                assert min(a,b) == 18
                counts[a-18][b-18] -= 1
            assert counts == [[0, 0, 49, 113], [0, 419, 4823, 3765],
                              [58, 4085, 20444, 9391], [158, 4286, 11287, 3292]]
            assert len(remaining) == 62170
            print(f'Also excluded {len(ids)} by complete margin prices.', file=sys.stderr)
            radial = read_rows(aux/'radial.txt')
            radial_ids = {i for i,*_ in radial}
            assert radial_ids <= remaining and len(radial_ids) == len(radial) == 188
            assert all(0 <= t <= c <= n and t <= v for i,n,c,t,v in radial)
            layers = {866:0,874:0,882:0,890:0,898:0}
            for i in radial_ids:
                layers[vacancy_moment(rows[i])] += 1
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
            remaining -= radial_ids
            assert list(layers.values()) == [9, 30, 35, 48, 66]
            assert counts == [[0, 0, 49, 113], [0, 419, 4810, 3763], [58, 4083, 20361, 9385], [158, 4267, 11233, 3283]]
            assert len(remaining) == 61982
            print(f'Also excluded {len(radial)} in the five outermost remaining layers.', file=sys.stderr)
            ranked = read_rows(aux/'ranked.txt')
            ranked_ids = {i for i,*_ in ranked}
            assert ranked_ids <= remaining and len(ranked_ids) == len(ranked) == 3735
            assert all(0 <= t <= c <= n and t <= v for i,n,c,t,v in ranked)
            assert [sum(col) for col in list(zip(*ranked))[1:]] == [28449665,1278357,1274526,654118669]
            for i in ranked_ids:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
            remaining -= ranked_ids
            assert counts == [[0,0,49,113],[0,367,4358,3508],[58,3718,19188,8916],[158,3977,10678,3159]]
            assert len(remaining) == 58247 and min(rows[i][0] for i in remaining) == 50
            print(f'Also excluded {len(ranked)} in the ranked batch.', file=sys.stderr)
            further = read_rows(aux/'further.txt')
            further_ids = {i for i,*_ in further}
            assert further_ids <= remaining and len(further_ids) == len(further) == 1647
            assert all(0 <= t <= c <= n and t <= v for i,n,c,t,v in further)
            assert [sum(col) for col in list(zip(*further))[1:]] == [
                15567832, 848396, 846306, 494120970]
            assert sum(rows[i][0] == 50 for i in further_ids) == 42
            singles = [0]*11
            for i in further_ids:
                singles[rows[i][1:].count(1)] += 1
            assert singles[2::2] == [47, 383, 773, 375, 69]
            for i in further_ids:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
            remaining -= further_ids
            assert counts == [[0, 0, 49, 113], [0, 300, 4164, 3365],
                              [56, 3537, 18678, 8723], [158, 3857, 10488, 3112]]
            assert len(remaining) == 56600 and min(rows[i][0] for i in remaining) == 52
            assert sum(counts[0]) + sum(row[0] for row in counts[1:]) == 376
            singles = [0]*11
            for i in remaining:
                singles[rows[i][1:].count(1)] += 1
            assert singles[2::2] == [3112, 19211, 25900, 7972, 405]
            print(f'Also excluded {len(further)} in the fourth batch, including all 42 '
                  'remaining cases at budget 50.', file=sys.stderr)
            window = read_rows(aux/'window.txt')
            window_ids = {i for i,*_ in window}
            assert window_ids <= remaining and len(window_ids) == len(window) == 1200
            assert all(0 <= t <= c <= n and t <= v for i,n,c,t,v in window)
            assert [sum(col) for col in list(zip(*window))[1:]] == [9237965, 517684, 515199, 444022624]
            assert sum(rows[i][0] == 52 for i in window_ids) == 29
            for i in window_ids:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
            remaining -= window_ids
            assert counts == [[0, 0, 49, 113], [0, 300, 4081, 3294], [56, 3452, 18234, 8514], [158, 3795, 10307, 3047]]
            assert len(remaining) == 55400 and min(rows[i][0] for i in remaining) == 54
            assert sum(counts[0]) + sum(row[0] for row in counts[1:]) == 376
            singles = [0]*11
            for i in remaining:
                singles[rows[i][1:].count(1)] += 1
            assert singles[2::2] == [3047, 18821, 25323, 7804, 405]
            print(f'Also excluded {len(window)} in the fifth batch.', file=sys.stderr)
            # In the even color, S=x+y-27 is odd and H=x-y is even.
            # Independent profile reversals preserve both centered intervals.
            labels = list(range(-27, 28, 2)) + list(range(-26, 27, 2))
            central = [j for j, v in enumerate(labels, 1) if abs(v) <= 8]
            assert len(central) == 17
            missed = {i for i in remaining if any(rows[i][j] == 0 for j in central)}
            center = read_rows(aux/'center.txt')
            assert center == [(3133, 28374, 3687, 3682, 48767773)]
            assert missed == {i for i, *_ in center} == {3133}
            assert [labels[j-1] for j in central if not rows[3133][j]] == [8]
            remaining -= missed
            print('Excluded 3133, the only profile missing a central diagonal.',
                  file=sys.stderr)

            cluster = here.parent/'cluster28'
            groups = read_rows(cluster/'groups.txt')
            records = read_rows(cluster/'records.txt')
            assert len(groups) == len(records) == 19
            clustered = set()

            def key(i):
                d = rows[i][1:]
                p = sum(x*y for x,y in zip(d[:28], labels[:28]))
                q = sum(x*y for x,y in zip(d[28:], labels[28:]))
                return abs(p), abs(q), vacancy_moment(rows[i])

            for (size, *members), (k, first, n, s, a, t, v) in zip(groups, records):
                assert 1 <= size == k == len(members) <= 63 and members[0] == first
                assert len(set(members)) == size and set(members) <= remaining
                assert not clustered.intersection(members)
                assert 0 <= t <= n and t <= v and t <= a <= s <= n*k and a <= t*k
                assert len({key(i) for i in members}) == 1
                clustered.update(members)
            assert len(clustered) == 566
            assert [sum(col) for col in list(zip(*records))[2:]] == [
                389471, 962511, 961644, 37119, 409559349]
            if not args.records_only:
                subprocess.run([sys.executable, '-B', cluster/'replay.py'],
                               check=True, stdout=sys.stderr)
            for i in missed | clustered:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
            remaining -= clustered
            assert counts == [[0, 0, 47, 113], [0, 290, 4014, 3253],
                              [55, 3367, 18056, 8462], [158, 3758, 10242, 3018]]
            assert len(remaining) == 54833 and min(rows[i][0] for i in remaining) == 54
            assert sum(counts[0]) + sum(row[0] for row in counts[1:]) == 373
            singles = [0]*11
            central_counts = {}
            both = {}
            for i in remaining:
                singles[rows[i][1:].count(1)] += 1
                assert all(rows[i][j] > 0 for j in central)
                u = [labels[j-1] for j in central if j <= 28 and rows[i][j] == 1]
                v = [labels[j-1] for j in central if j > 28 and rows[i][j] == 1]
                assert len(u) <= 1 and len(v) <= 1
                pair = len(u), len(v)
                central_counts[pair] = central_counts.get(pair, 0) + 1
                if u and v:
                    both[i] = u[0], v[0]
            assert singles[2::2] == [3018, 18704, 25067, 7652, 392]
            assert central_counts == {(0, 0): 50180, (0, 1): 2662, (1, 0): 1988, (1, 1): 3}
            assert both == {41230: (-7, -8), 41275: (-7, -6), 44845: (-5, -8)}
            print('Also excluded 566 in 19 shared searches. All remaining profiles '
                  'meet the 17 central diagonals and double at least 15.', file=sys.stderr)
            bands = read_rows(aux/'bands.txt')
            removed = {i for i,*_ in bands}
            assert removed <= remaining and len(removed) == len(bands) == 5
            assert all(0 <= t <= c <= o and t <= v for i,o,c,t,v in bands)
            assert [sum(col) for col in list(zip(*bands))[1:]] == [159677, 17774, 17746, 158724102]
            for i in removed:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
                singles[rows[i][1:].count(1)] -= 1
            remaining -= removed
            assert counts == [[0, 0, 47, 113], [0, 290, 4014, 3253], [55, 3367, 18056, 8461], [158, 3758, 10239, 3017]]
            assert len(remaining) == 54828 and min(rows[i][0] for i in remaining) == 54
            assert singles[2::2] == [3017, 18700, 25067, 7652, 392]
            mins, maxs = [100]*28, [0]*28
            for i in remaining:
                deficits = [0]*28
                for level, w in zip(labels, rows[i][1:]):
                    deficits[abs(level)] += 2-w
                total = 0
                for t, w in enumerate(deficits):
                    total += w
                    mins[t] = min(mins[t],total)
                    maxs[t] = max(maxs[t],total)
            assert mins == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 4, 8, 12, 16, 20, 24]
            assert maxs == [1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 4, 4, 5, 6, 8, 10, 12, 15, 19, 22, 24]
            print('Excluded 5 further profiles. The 17 central diagonals '
                  'have at least 15 doubles.', file=sys.stderr)
            rings = read_rows(aux/'rings.txt')
            removed = {i for i,*_ in rings}
            assert removed <= remaining and len(removed) == len(rings) == 6
            assert all(0 <= t <= c <= o and t <= v for i,o,c,t,v in rings)
            assert [sum(col) for col in list(zip(*rings))[1:]] == [233852, 62874, 62378, 6931998473]
            for i in removed:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
                singles[rows[i][1:].count(1)] -= 1
            remaining -= removed
            assert counts == [[0, 0, 47, 113], [0, 290, 4014, 3253], [55, 3367, 18056, 8461], [158, 3758, 10237, 3013]]
            assert len(remaining) == 54822 and min(rows[i][0] for i in remaining) == 54
            assert singles[2::2] == [3013, 18698, 25067, 7652, 392]
            central19 = [j for j,z in enumerate(labels,1) if abs(z)<=9]
            assert len(central19) == 19
            assert {i for i in remaining | removed if any(rows[i][j]==0 for j in central19)} == {73023}
            assert 73023 in removed
            mins, maxs = [100]*28, [0]*28
            for i in remaining:
                deficits = [0]*28
                for level, w in zip(labels, rows[i][1:]):
                    deficits[abs(level)] += 2-w
                total = 0
                for t, w in enumerate(deficits):
                    total += w
                    mins[t] = min(mins[t],total)
                    maxs[t] = max(maxs[t],total)
            assert mins == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 4, 8, 12, 16, 20, 24]
            assert maxs == [1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 4, 5, 6, 8, 10, 12, 15, 19, 22, 24]
            print('Excluded 6 further profiles. The 19 central diagonals are all occupied and '
                  'at least 17 are double.', file=sys.stderr)
            flex = here.parent/'unsplit28'
            newer = read_rows(flex/'profiles.txt')
            removed = {i for i,n in newer}
            assert removed <= remaining and len(removed) == len(newer) == 31
            assert all(n>0 for i,n in newer) and sum(n for i,n in newer) == 1725786685
            if not args.records_only:
                subprocess.run([sys.executable, '-B', flex/'replay.py', '--new'],
                               check=True, stdout=sys.stderr)
            for i in removed:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
                singles[rows[i][1:].count(1)] -= 1
            remaining -= removed
            assert counts == [[0, 0, 47, 113], [0, 290, 4013, 3245], [55, 3367, 18049, 8451], [158, 3758, 10234, 3011]]
            assert len(remaining) == 54791 and min(rows[i][0] for i in remaining) == 54
            assert singles[2::2] == [3011, 18685, 25052, 7651, 392]
            assert sum(counts[0])+sum(r[0] for r in counts[1:]) == 373
            mins, maxs = [100]*28, [0]*28
            central_counts = {}
            for i in remaining:
                deficits = [0]*28
                pair = [0,0]
                for j,(level, w) in enumerate(zip(labels, rows[i][1:])):
                    deficits[abs(level)] += 2-w
                    if abs(level) <= 8:
                        pair[j >= 28] += 2-w
                key = tuple(pair)
                central_counts[key] = central_counts.get(key, 0) + 1
                total = 0
                for t, w in enumerate(deficits):
                    total += w
                    mins[t] = min(mins[t],total)
                    maxs[t] = max(maxs[t],total)
            assert mins == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 4, 8, 12, 16, 20, 24]
            assert maxs == [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 4, 5, 6, 8, 10, 12, 15, 18, 21, 24]
            assert central_counts == {(0, 0): 50141, (0, 1): 2662, (1, 0): 1988}
            print('Excluded 31 more cases with flexible axial counts. '
                  'At most two points outside radius 25.', file=sys.stderr)
            plain = read_rows(flex/'outer.txt')
            groups = read_rows(flex/'batch.txt')
            guided = here.parent/'guided28'
            trials = read_rows(guided/'profiles.txt')
            assert len(plain) == 8 and sum(n for i,n in plain) == 234472897
            assert all(n>0 for i,n in plain)
            assert all(k == len(group) and calls>0 for k,*group,calls in groups)
            assert sum(v[0] for v in groups)==3 and sum(v[-1] for v in groups)==25222592
            assert len(trials) == 11 and sum(t[1] for t in trials) == 2130444039
            assert all(n>0 and 0<=depth<=42 and 0<=extra<=10 and 0<=mode<=15
                       for i,n,depth,extra,mode in trials)
            removed = ({i for i,n in plain} | {i for row in groups for i in row[1:-1]}
                       | {row[0] for row in trials})
            assert len(removed) == 22 and removed <= remaining
            def short(i):
                return sum(w==2 and abs(z)>=23 for z,w in zip(labels,rows[i][1:]))
            assert {i for i in remaining if short(i)>=3} == {48973,49011,56682}
            assert {i for i in remaining if sum(2-w for z,w in zip(labels,rows[i][1:])
                                               if abs(z)<=9)>=2} == {
                35835,35836,35887,35919,35941,35942,35944,47626,47753,73011,73634}
            if not args.records_only:
                for command in [[flex/'replay.py','--outer'],[flex/'batch.py'],[guided/'replay.py']]:
                    subprocess.run([sys.executable,'-B',*command],check=True,stdout=sys.stderr)
            for i in removed:
                a = rows[i][1:29].count(2)
                b = rows[i][29:].count(2)
                counts[a-18][b-18] -= 1
                singles[rows[i][1:].count(1)] -= 1
            remaining -= removed
            assert counts == [[0, 0, 47, 113], [0, 290, 4010, 3245], [55, 3367, 18047, 8447], [158, 3758, 10226, 3006]]
            assert len(remaining) == 54769 and min(rows[i][0] for i in remaining) == 54
            assert singles[2::2] == [3006, 18673, 25050, 7648, 392]
            assert sum(counts[0])+sum(r[0] for r in counts[1:]) == 373
            mins, maxs = [100]*28, [0]*28
            central_counts, short_counts = {}, {}
            for i in remaining:
                deficits = [0]*28
                pair = [0,0]
                for j,(level, w) in enumerate(zip(labels, rows[i][1:])):
                    deficits[abs(level)] += 2-w
                    if abs(level) <= 9:
                        pair[j >= 28] += 2-w
                key = tuple(pair)
                central_counts[key] = central_counts.get(key, 0) + 1
                k = short(i)
                short_counts[k] = short_counts.get(k, 0) + 1
                total = 0
                for t, w in enumerate(deficits):
                    total += w
                    mins[t] = min(mins[t],total)
                    maxs[t] = max(maxs[t],total)
            assert mins == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 4, 8, 12, 16, 20, 24]
            assert maxs == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 4, 5, 6, 8, 10, 12, 15, 18, 21, 24]
            assert central_counts == {(0, 0): 48732, (0, 1): 2653, (1, 0): 3384}
            assert short_counts == {0: 38767, 1: 15099, 2: 903}
            print('Excluded 22 more profiles. At most two doubles on the ten shortest diagonals. '
                  'At least 18 doubles on the 19 central lines.',file=sys.stderr)
        remaining = sorted(remaining)
        z = [vacancy_moment(r) for r in rows]
        m = min(z[i] for i in remaining)
        assert all(w % 8 == 2 for w in z)
        if args.all_prices:
            assert m == 906 and sum(w < m for w in z) == 1627
        print(f'{len(indices)} moment exclusions and {len(twelve)} separate twelve.py exclusions. '
              f'{len(remaining)} profiles remain.', file=sys.stderr)
        print(f'{sum(w < m for w in z)} profiles with vacancy moment below {m} eliminated. '
              f'Maximum sum of squared distances is bounded by {7308 - m/4:g}.', file=sys.stderr)
        print(f'Minimum remaining price budget {min(rows[i][0] for i in remaining)}.', file=sys.stderr)
        if args.emit:
            print(*remaining, sep='\n')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    main()
