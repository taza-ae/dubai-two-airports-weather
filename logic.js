const group=data.filter(r=>r.period===v.period), a=group.find(r=>r.hour===+v.hour), clock=h=>String(h).padStart(2,'0')+':00'
const warmer=a.gap_c>0?'DXB':a.gap_c<0?'DWC':'Neither', direction=a.dxb_west_north/a.dxb_directions
view([['DXB mean',f(a.dxb_c)+' °C'],['DWC mean',f(a.dwc_c)+' °C'],['DXB minus DWC',f(a.gap_c)+' °C']],
 clock(a.hour)+' in Dubai. '+warmer+' was warmer on average across '+f(a.pairs)+' paired dates. DXB had '+f(a.dxb_ge30)+' readings of at least 30 °C and DWC had '+f(a.dwc_ge30)+'. At DXB, '+pct(direction*100)+' of reported directions fell between west and north.',
 ['Local time','DXB °C','DWC °C','DXB warmer','Tied','DWC warmer','Pairs'], group.map(r=>[clock(r.hour),f(r.dxb_c),f(r.dwc_c),r.dxb_higher,r.equal,r.dwc_higher,r.pairs]),clock(a.hour))
