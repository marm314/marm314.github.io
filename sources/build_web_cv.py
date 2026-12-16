import zipfile,sys,re,os
src,d,out,strip=sys.argv[1:5]
def build(srcodt,d,out,strip):
    zi=zipfile.ZipFile(srcodt);zo=zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED)
    names=zi.namelist()
    for n in ['mimetype']+[n for n in names if n!='mimetype']:
        data=zi.read(n)
        if n=='content.xml':
            data=open(d+'/content.xml','rb').read()
            if strip=='1':
                x=data.decode('utf8')
                x=re.sub(r'<text:p [^>]*>(?:(?!</text:p>).)*(?:Date|Place) of birth(?:(?!</text:p>).)*</text:p>','',x,flags=re.S)
                data=x.encode('utf8')
        zo.writestr(n,data,zipfile.ZIP_STORED if n=='mimetype' else zipfile.ZIP_DEFLATED)
    zo.close()
build(src,d,out,strip)
