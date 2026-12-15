from pathlib import Path
import hashlib, json, subprocess, re
from fractions import Fraction as F
import pymupdf

here = Path(__file__).resolve().parent
import sys
root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else here.parents[5]
assert (root/'tools').is_dir()
ev = here/'evidence'
sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
def check(src, dest):
    file = ev/src
    assert file.read_bytes()==(root/'docs/masullo'/dest).read_bytes()
    return json.loads(file.read_bytes())
a=check('balanced.json','s-local-equal-ratio-refined-enclosure.json')
b=check('spectral.json','s-local-spectral-trial.json')
for k,v in b['inputs_sha256'].items():
    assert sha(root/k)==v
assert sha(root/'tools/s_local_equal_ratio.py')==a['quadrature_source_sha256']
assert sha(root/'tests/lean/E2AGeometricTraceTest.lean')==a['proof_source_sha256']
assert a['retained_kernels']==598 and a['flint_precision_bits']==b['precision_bits']==106
assert a['python_flint_version']==b['python_flint']=='0.9.0'
assert list(map(F,a['d1_rational_enclosure']))==[F('-4.032317'), F('-3.999820')]
l,u=map(F,a['balanced_limit_rational_enclosure'])
def ball(s):
    value,r=s.strip('[]').split(' +/- ')
    return F(value),F(r)
x,dx=ball(a['balanced_limit_lower'])
y,dy=ball(a['balanced_limit_upper'])
assert l<x-dx<x+dx<y-dy<y+dy<u
assert l==F('7.877108') and u==F('7.942102') and l/2==F('3.938554')
for i,pair,direct in [(0,[-516978,3061002],[-7680826646,7668883026]),(2,[1896243,2943187],[-7680708830,7666469805])]:
    row=b['directions'][i]
    assert row['centered_row']==row['best']==pair and row['direct']==direct
    assert b['interval_scale']==10**6
# Rebuild the collected shell weights from the formula in Appendix A.
from collections import defaultdict
weights=defaultdict(F)
assert (a['negative_s_unit_depth'],a['shell_depth'])==(12,14)
for sign in (-1,1):
    weights[sign,-1]+=1
    weights[sign,0]-=1
    for n in range(-12,14):
        arg=sign*F(2)**(-n)
        for j in range(max(0,n),14):
            weights[arg,j]+=F(2)**(-1-j)
            weights[arg,j-1]-=F(2)**(-1-j)
assert sum(bool(x) for x in weights.values())==598 and a['quadrature_calls']==6*598
weight=sum(abs(c)*F(2)**j for (_,j),c in weights.items())
assert weight==F(327,2)
assert F(a['endpoint_trim'])==F(2)**-36 and F(a['endpoint_rounding_total_cap'])==F(2)**-96
assert F(a['omitted_endpoint_error'])==82000*(8*F(2)**-36+F(2)**-96)*weight<F('0.001561')
# Sum the high shells termwise in geometric moments and the negative units.
shells=F(6100,6)*F(4)**-14*((64*29+F(8,3)+576)*F(4,3)+128*F(4,9))
assert shells+F(7,2)*F(2)**-14+F(6100,6)*F(32,9)*F(4)**-12==F(a['omitted_series_error'])==F(54271,4194304)
def width(i,key):
    low,high=b['directions'][i][key]
    return high-low
def reduction(key):
    return 100*(1-F(width(2,key),width(0,key)))
assert F('70.735')<reduction('centered_row')<F('70.745')
assert F('0.01645')<reduction('direct')<F('0.01655')
# The sign test uses only the independent local allowance and the center.
scale=b['interval_scale']
assert 0<b['c9'][0][0]<=b['c9'][0][1]<F('0.556')*scale
# exp(3)>16 by a positive Taylor partial sum, so log(16)<3.
assert 1+3+F(9,2)+F(27,6)+F(81,24)>16 and F('0.556')*3<2
zl,zu=b['directions'][2]['centered_row']
assert 0<zl<zu<3*scale
assert b['local']==[-244488285,256431905] and b['local'][0]<-3*scale<3*scale<b['local'][1]
print('Width reductions (%)',float(reduction('centered_row')),float(reduction('direct')))
pdf=here/'cutoff-uniformity.pdf'
doc=pymupdf.open(pdf)
assert len(doc)==5
links=set()
external={
    'https://doi.org/10.5281/zenodo.24997096',
    'https://github.com/Flamehaven-Labs/riemann-evidence-atlas/actions/runs/49217694096/job/151411859311',
    'https://github.com/Flamehaven-Labs/riemann-evidence-atlas/releases/tag/v0.5.0',
    'https://arxiv.org/abs/1802.07942',
    'https://lean-lang.org/doc/reference/latest/Axioms/',
    'https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf',
}
for i,p in enumerate(doc):
    assert 'MATHEMATICAL NOTE' in p.get_text() and 'v1.0' in p.get_text()
    assert not any('\ufffd' in t[4] for t in p.get_text('words'))
    assert all(p.rect.contains(pymupdf.Rect(*t[:4])) for t in p.get_text('words'))
    assert all(doc.extract_font(t[0])[3] for t in p.get_fonts())
    for a in p.get_links():
        url=a['uri']
        links.add(url)
        if url in external: continue
        prefix='https://github.com/Flamehaven-Labs/riemann-evidence-atlas/blob/v0.5.0/'
        assert url.startswith(prefix)
        src,_,frag=url[len(prefix):].partition('#')
        buf=subprocess.check_output(['git','show','v0.5.0:'+src],cwd=root)
        assert buf==(root/src).read_bytes()
        if frag.startswith('L'): assert int(frag.split('L')[-1])<=len(buf.splitlines())
        elif frag: assert any(line.lstrip('# ').lower()==frag.replace('-',' ') for line in buf.decode().splitlines() if line.startswith('#'))
assert external <= links and len(links)==26, (len(links),external-links)
assert doc[0].search_for('ABSTRACT')
for pin in ('49217694096','4484a47fc985','0df444a360ea','proof-guide.md'):
    assert doc[4].search_for(pin),pin
tex=(here/'cutoff-uniformity.tex').read_text(encoding='utf8')
for snippet in (r'For $r>0$',r'K_r(0)=2r',r'[-244.488285,256.431905]$ for $\Tr(TK_q)$'):
    assert snippet in tex,snippet
assert doc[2].search_for('Riemann zeta') and doc[3].search_for('82000') and doc[3].search_for('327/2')
assert doc[4].search_for('Relation to earlier work')
assert any(link.endswith('s_local_equal_ratio.py#L54-L61') for link in links)
guide=(here/'proof-guide.md').read_text(encoding='utf8')
assert 'moving-exponent corollary' not in guide
for link in re.findall(r'\]\(([^)]+)\)',guide):
    if not link.startswith('https://'):
        assert (here/link).is_file(),link
assert 'https://doi.org/10.5281/zenodo.25015261' in guide
for name in ['small_limit_of_sqrt_bound','band_limit_finite_ratio','band_limit_diverging_ratio','band_difference_inv_ratio','quadratic_cutoff_limit']:
    assert doc[4].search_for(name),name
    n=next(i for i,line in enumerate((ev/'E2ASLocalCutoffSchedule.lean').read_text('utf8').splitlines(),1) if line.startswith('theorem '+name+' '))
    assert any(f'E2ASLocalCutoffSchedule.lean#L{n}-' in url for url in links)
for file in ['tests/lean/E2ASLocalCutoffSchedule.lean','formal/landau/lean-toolchain','formal/landau/lake-manifest.json','formal/landau/lakefile.toml','docs/masullo/s-local-cutoff-schedule-windows-replay.json','docs/masullo/s-local-cutoff-schedule-colab-replay.json','docs/masullo/S_LOCAL_BAND_LIMITS.md','LICENSE']:
    assert subprocess.check_output(['git','show','v0.5.0:'+file],cwd=root)==(ev/Path(file).name).read_bytes(),file
for val in ['4.032317','3.999820','7.877108','7.942102','3.938554']:
    assert doc[1].search_for(val)
for val in ['0.516978','3.061002','1.896243','2.943187','7680.826646','7668.883026','7680.708830','7666.469805']:
    assert doc[2].search_for(val)
for val in ['70.74%', '0.0165%']:
    assert doc[2].search_for(val)
for val in ['54271/4194304','0.001561','244.488285','256.431905','0.556']:
    assert doc[3].search_for(val)
assert any(x.endswith('#L215-L217') for x in links)
source=(root/'tools/s_local_spectral_trial.py').read_text('utf8').splitlines()
assert 'imaginary = pair_change' in source[214] and 'reversed phase' in source[216]
print("PASS. 2 identical reports, input pins, rational endpoints, 4 table cells, 5 pages, embedded fonts, 26 distinct reference targets.")
print('PDF SHA256',sha(pdf))
