import os
import json
import time

import pandas as pd

import urllib.request
from urllib import request, parse

class Data_analysis:
    def prepare_folders(self):
        f=open("list_genomes.txt","r")
        for line in f:
            print(line)
            sp=line.split(" - Overview")[0].replace(' ','_').replace('.','').replace('/','').lower()
            if (not os.path.isdir(sp)):
                os.system('mkdir '+sp)
        f.close()
        
    def prepare_list_to_mapping(self):
        for d in os.listdir("."):
            if(os.path.isdir(d)):
                prots=set()
                prots2=set()
            
                p=open(d+'/hpidb_pos.tsv','w')
                p.close()
                
                g=open(d+"/hpidb_entries_unique.txt","w")
                g.close()
                
                
                g=open(d+"/entries_unique.txt","w")
                p=open(d+'/dataset_pos.tsv','w')
                n=open(d+'/dataset_neg.tsv','w')
                
                for f in os.listdir("./"+d):
                    if(f.find("protein.links")!=-1):
                        pathogen_root=f.split('.')[0]
                        
                for f in os.listdir("./"+d):
                    if(f.endswith(".gz")):
                        os.system("gzip -d "+d+"/"+f)
                        
                    if(f.find("protein.links")!=-1):
                        i=0
                        fp=open(d+"/"+f.replace('.gz',''), "r")
                        for line in fp:
                            if(i>0):
                                l=line.replace('\n','').split(" ")
                                score=float(l[-1])
                                if(score>=700 or score<=400):
                                    p1=l[0]
                                    if(not p1 in prots):
                                        prots.add(p1)
                                    
                                    p2=l[1]
                                    if(not p2 in prots):
                                        prots.add(p2)
                                        
                                    if(score>=700):
                                        p.write("%s\t%s\t%s\t%s\t1\n" %(p1, p2, pathogen_root, pathogen_root) )    
                                    if(score<=300):
                                        n.write("%s\t%s\t%s\t%s\t0\n" %(p1, p2, pathogen_root, pathogen_root) )  
                            i+=1
                        fp.close()
                        
                        for pr in prots:
                            g.write(pr+'\n')
                        
                        os.system("gzip "+d+"/"+f.replace('.gz',''))
                       
                    if(f.endswith('.zip')):
                        os.system('rm -rf '+d+'/hpidb')
                        os.system("unzip "+d+"/"+f+" -d "+d+"/hpidb")
                        for ff in os.listdir(d+"/hpidb"):
                            if(ff.endswith('_res.tsv')):
                                i=0
                                fp=open(d+"/hpidb/"+ff,"r")
                                for line in fp:
                                    if(i>0):
                                        l=line.replace('\n','').split('\t')
                                        if(len(l)>=9):
                                            p1=l[4]
                                            pathogen = l[6].split("|")[-1]
                                            p2=l[8]
                                            host = l[10].split("|")[-1]
                                            if( p1.lower().startswith('uniprot_ac') and p2.lower().startswith('uniprot_ac') ):
                                                p1=p1.split(':')[1].split('-')[0]
                                                if(not p1 in prots2):
                                                    prots2.add(p1)
                                                    
                                                p2=p2.split(':')[1].split('-')[0]
                                                if(not p2 in prots2):
                                                    prots2.add(p2)
                                                
                                                with open(d+'/hpidb_pos.tsv','a') as out:  
                                                    #out.write("%s\t%s\t%s\t%s\t1\n" %(p1, p2, pathogen, host) )  
                                                    out.write("%s\t%s\t%s\t%s\t1\n" %(l[0], p2, pathogen_root, host) )  
                                    i+=1
                                fp.close()
                                
                        with open(d+"/hpidb_entries_unique.txt","a") as out:
                            for pr in prots2:
                                out.write(pr+'\n')
                
                g.close()    
                p.close()    
                n.close()  
                            
        
    def _prepare_predprin_data(self, dat):
        if(not os.path.isfile('sequence_data/'+dat[1]+".fasta" )):
            f=open('sequence_data/'+dat[1]+'.fasta','a')
            f.write(">%s\n%s\n" %(dat[1], dat[-1]) )
            f.close()
            
        if(not os.path.isfile('annotation_data/'+dat[1]+".tsv" )):
            car=[]
            cc=dat[6]
            if(cc!=''):
                for a in cc.split(';'):
                    car.append(a.split(" ")[-1].replace('[','').replace(']','') )
            if(len(car)==0):
                car='None'
            else:
                car=' '.join(car)
            
            far=[]
            mf=dat[7]
            if(mf!=''):
                for a in mf.split(';'):
                    far.append(a.split(" ")[-1].replace('[','').replace(']','') )
            if(len(far)==0):
                far='None'
            else:
                far=' '.join(far)
            
            par=[]
            bp=dat[8]
            if(bp!=''):
                for a in bp.split(';'):
                    par.append(a.split(" ")[-1].replace('[','').replace(']','') )
            if(len(par)==0):
                par='None'
            else:
                par=' '.join(par)
            
            kk=[]
            kos=dat[9]
            if(kos!=''):
                for a in kos.split(';'):
                    if(a!=''):
                        kk.append(a)
            if(len(kk)==0):
                kk='None'
            else:
                kk=' '.join(kk)
            
            pfam=[]
            pf=dat[10]
            if(pf!=''):
                for a in pf.split(';'):
                    if(a!=''):
                        pfam.append(a)
            if(len(pfam)==0):
                pfam='None'
            else:
                pfam=' '.join(pfam)
            
            data=[dat[1], car, far, par, kk, pfam]
                        
            f=open('annotation_data/'+dat[1]+'.tsv','a')
            f.write( ('\t'.join(data))+"\n" )
            f.close()
    
    def _get_ref_seq_identifiers_hpidb(self, folder):
        ids=[]
        f=open(folder+'/hpidb_entries_unique.txt','r')
        for line in f:
            l=line.replace('\n','')
            ids.append(l)
        f.close()  
        
        f = open(folder+'/hpidb_data_uniprot_proteins.tsv','w')
        f.close()
        
        print("----> HPIDB-Mapping ", folder, " - Quantity: ", len(ids))
        j=1
        for p in ids:
            try:
                link="https://rest.uniprot.org/uniprotkb/stream?fields=accession%2Creviewed%2Cid%2Cprotein_name%2Cec%2Cgo_c%2Cgo_f%2Cgo_p%2Cxref_ko%2Cxref_pfam%2Cxref_drugbank%2Clength%2Corganism_name%2Csequence&format=tsv&query="+p
                resp= urllib.request.urlopen(link)
                data=resp.read()
                encoding = resp.info().get_content_charset('utf-8')
                
                text=data.decode(encoding).split('\n')[1:]
                for line in text:
                    l=line.split("\t")
                    
                    if( len(l)>1 ):
                        self._prepare_predprin_data(l)
                    
                if(j==1):
                    text=data.decode(encoding).split('\n')
                    
                with open(folder+'/hpidb_data_uniprot_proteins.tsv','a') as f:
                    f.write( ('\n'.join(text)))
            except:
                print(p)
            j+=1
    
    def _get_ref_seq_identifiers_hpidb_batch(self, folder):
        ids=[]
        f=open(folder+'/hpidb_entries_unique.txt','r')
        for line in f:
            l=line.replace('\n','')
            ids.append(l)
        f.close()  
        
        f = open(folder+'/hpidb_data_uniprot_proteins.tsv','w')
        f.close()
        
        print("----> HPIDB-Mapping ", folder, " - Quantity: ", len(ids))
        j=1
        for i in range(0,len(ids),10000):
            print('part', j)
            subids=ids[i:i+10000]
            
            dat={}
            dat['ids']=','.join(subids)
            dat['from']='UniProtKB_AC-ID'
            dat['to']='UniProtKB'
            data = parse.urlencode(dat).encode()
            req =  request.Request('https://rest.uniprot.org/idmapping/run', data=data) # this will make the method "POST"
            resp = request.urlopen(req)
            parsed=json.loads(resp.read().decode("utf-8"))
            job=parsed['jobId'] 
            
            time.sleep(10)
            check=False
            while(not check):
                try:
                    link="https://rest.uniprot.org/idmapping/uniprotkb/results/stream/"+job+"?fields=accession%2Creviewed%2Cid%2Cprotein_name%2Cec%2Cgo_c%2Cgo_f%2Cgo_p%2Cxref_ko%2Cxref_pfam%2Cxref_drugbank%2Clength%2Corganism_name%2Csequence&format=tsv"
                    resp= urllib.request.urlopen(link)
                    data=resp.read()
                    encoding = resp.info().get_content_charset('utf-8')
                    
                    ss=set()
                    text=data.decode(encoding).split('\n')[1:]
                    #print('\tlength data uniprot: ', len(text))
                    for line in text:
                        l=line.split("\t")
                        
                        if( len(l)>1 ):
                            self._prepare_predprin_data(l)
                            
                            if(not l[1] in ss):
                                with open(folder+'/sequences.fasta','a') as f:
                                    f.write(">%s\n%s\n" %(l[1], l[-1]) )
                                ss.add(l[1])
                        
                    if(j==1):
                        text=data.decode(encoding).split('\n')
                        
                    with open(folder+'/hpidb_data_uniprot_proteins.tsv','a') as f:
                        f.write( ('\n'.join(text)))
                    check=True
                except:
                    check=False
            
            j+=1
    
    def _get_ref_seq_identifiers(self, folder):
        ids=[]
        f=open(folder+'/entries_unique.txt','r')
        for line in f:
            l=line.replace('\n','')
            ids.append(l)
        f.close()  
        
        f = open(folder+'/data_uniprot_proteins.tsv','w')
        f.close()
        
        f = open(folder+'/sequences.fasta','w')
        f.close()
        
        print("----> Mapping ", folder, " - Quantity: ", len(ids))
        j=1
        for i in range(0,len(ids),10000):
            print('part', j)
            subids=ids[i:i+10000]
            f=open(folder+'/ids_part-'+str(j)+'.tsv','w')
            f.write('\n'.join(subids))
            f.close()
            
            dat={}
            dat['ids']=','.join(subids)
            dat['from']='STRING'
            dat['to']='UniProtKB'
            data = parse.urlencode(dat).encode()
            req =  request.Request('https://rest.uniprot.org/idmapping/run', data=data) # this will make the method "POST"
            resp = request.urlopen(req)
            parsed=json.loads(resp.read().decode("utf-8"))
            job=parsed['jobId'] 
            
            time.sleep(10)
            check=False
            while(not check):
                try:
                    link="https://rest.uniprot.org/idmapping/uniprotkb/results/stream/"+job+"?fields=accession%2Creviewed%2Cid%2Cprotein_name%2Cec%2Cgo_c%2Cgo_f%2Cgo_p%2Cxref_ko%2Cxref_pfam%2Cxref_drugbank%2Clength%2Corganism_name%2Csequence&format=tsv"
                    resp= urllib.request.urlopen(link)
                    data=resp.read()
                    encoding = resp.info().get_content_charset('utf-8')
                    
                    ss=set()
                    text=data.decode(encoding).split('\n')[1:]
                    #print('\tlength data uniprot: ', len(text))
                    for line in text:
                        l=line.split("\t")
                        
                        if( len(l)>1 ):
                            self._prepare_predprin_data(l)
                            
                            if(not l[1] in ss):
                                with open(folder+'/sequences.fasta','a') as f:
                                    f.write(">%s\n%s\n" %(l[1], l[-1]) )
                                ss.add(l[1])
                        
                    if(j==1):
                        text=data.decode(encoding).split('\n')
                        
                    with open(folder+'/data_uniprot_proteins.tsv','a') as f:
                        f.write( ('\n'.join(text)))
                    check=True
                except:
                    check=False
            
            j+=1
    
    def execute_mapping(self):  
        if(not os.path.isdir("sequence_data")):
            os.system('mkdir sequence_data')
        if(not os.path.isdir("annotation_data")):
            os.system('mkdir annotation_data')
        
        for d in os.listdir("."):
            if(os.path.isdir(d) and (not d.endswith("_data")) ):
                print("----> Genome ", d)

                if(not os.path.isfile(d+'/data_uniprot_proteins.tsv')):
                    self._get_ref_seq_identifiers_hpidb_batch(d)
                if(not os.path.isfile(d+'/hpidb_data_uniprot_proteins.tsv')):
                    self._get_ref_seq_identifiers(d)
                
                m={}
                i=0
                f=open(d+'/data_uniprot_proteins.tsv',"r")
                for line in f:
                    if(i>0):
                        l=line.replace('\n','').split("\t")
                        m[l[0]]=l[1]
                    i+=1
                f.close()
                
                p=open(d+'/uniprot_dataset_pos.tsv','w')
                f=open(d+'/dataset_pos.tsv',"r")
                for line in f:
                    l=line.replace('\n','').split("\t")
                    if(l[0] in m.keys() and l[1] in m.keys()):
                        p.write("%s\t%s\t%s\t%s\t%s\n" %(m[l[0]], m[l[1]], l[2], l[3], l[4]) )
                f.close()
                p.close()
                
                n=open(d+'/uniprot_dataset_neg.tsv','w')
                f=open(d+'/dataset_neg.tsv',"r")
                for line in f:
                    l=line.replace('\n','').split("\t")
                    if(l[0] in m.keys() and l[1] in m.keys()):
                        n.write("%s\t%s\t%s\t%s\t%s\n" %(m[l[0]], m[l[1]], l[2], l[3], l[4]) )
                f.close()
                n.close()
                
    def prepare_paramsInput_augmentation(self):  
        f=open('params_augmentation.tsv','w')
        f.write('genome\thpidb_seed_network\thpidb_search_method\ttarget_taxon\n')
        for d in os.listdir("."):
            if(os.path.isdir(d) and (not d.endswith("_data")) ):
                for gen in os.listdir("./"+d):
                    if(gen.find("protein.links")!=-1):
                        pathogen_root=gen.split('.')[0]
                f.write('%s\tresults.zip\thomology_search\t%s\n' %(d, pathogen_root) )
        f.close()
                
    def remove_analysis_resFolders(self):  
        for d in os.listdir("."):
            if(os.path.isdir(d) and (not d.endswith("_data")) ):
                os.system('rm -rf ./'+d+'/single-organism')
                os.system('rm -rf ./'+d+'/host-pathogen')
      
    def prepare_input_augmentation(self):
        if(not os.path.isdir('../input_augmentation')):
            os.system('mkdir ../input_augmentation')
        
        for d in os.listdir("."):
            if( os.path.isdir(d) and (not d.endswith("_data")) and os.path.isfile('./'+d+'/results.zip') ):
                if(not os.path.isdir('../input_augmentation/'+d)):
                    os.system('mkdir ../input_augmentation/'+d)
                os.system('cp ./'+d+'/results.zip ../input_augmentation/'+d+'/results.zip')
                #os.system('rm -rf ./'+d+'/results.zip')
                #os.system('rm -rf ../input_augmentation/'+d+'/results.zip')
                
    def clean_not_needed_files(self):
        ok_list = ["data_uniprot_proteins.tsv", "hpidb_data_uniprot_proteins.tsv", "uniprot_dataset_pos.tsv", "hpidb_pos.tsv"]
        for d in os.listdir("."):
            if(os.path.isdir(d) and (not d.endswith("_data")) ):
                dpath = os.path.join(".", d)
                for f in os.listdir( dpath ):
                    if( f not in ok_list ):
                        path = os.path.join( dpath, f )
                        os.system( f"rm -rf {path}" )
#import pymongo
class FeedDatabase:
    con=""
    db=""
    def __init__(self):
        self.con = pymongo.MongoClient("mongodb://localhost:27017/")
        self.db = self.con["tp_ppis"]
        
        # list databases
        # self.con.list_database_names()
        
        # list collections
        # self.db.list_collection_names()
        
        # create user
        # self.db.command( 'createUser', 'yasmmin', pwd='testesun', roles=[{'role': 'readWrite', 'db': 'tp_ppis'}] )
    
    def prepare_object(self, dat):
        car=[]
        cc=dat[6]
        if(cc!=''):
            for a in cc.split(';'):
                car.append(a.split(" ")[-1].replace('[','').replace(']','') )
        
        far=[]
        mf=dat[7]
        if(mf!=''):
            for a in mf.split(';'):
                far.append(a.split(" ")[-1].replace('[','').replace(']','') )
        
        par=[]
        bp=dat[8]
        if(bp!=''):
            for a in bp.split(';'):
                par.append(a.split(" ")[-1].replace('[','').replace(']','') )
        
        kk=[]
        kos=dat[9]
        if(kos!=''):
            for a in kos.split(';'):
                if(a!=''):
                    kk.append(a)
        
        pfam=[]
        pf=dat[10]
        if(pf!=''):
            for a in pf.split(';'):
                if(a!=''):
                    pfam.append(a)
        
        drugb=[]
        db=dat[11]
        if(db!=''):
            for a in db.split(';'):
                if(a!=''):
                    drugb.append(a)
        
        ecs=[]
        ec=dat[5]
        if(ec!=''):
            for a in ec.split(';'):
                if(a!=''):
                    ecs.append(a)
                    
        org=[dat[13]]
        
        names=[dat[4]]
        
        data={'ac': [dat[1]], 'go_cc': car, 'go_mf': far, 'go_bp': par, 'ko': kk, 'pfam': pfam, 'drugs': drugb, 'ec_number': ecs, 'organism': org, 'protein_names': names}
        
        return { 'protein': dat[1], 'annotations': data }
        
    def feed_protein_annotation(self):
        prots=set()
        prot_partners=set()
        maporg={}
        
        protcol=self.db['proteinAnnotations']
        ppicol=self.db['proteinInteraction']
        protcol.drop()
        ppicol.drop()
        
        # search
        # for x in protcol.find({ "protein": "Q13435"}):
        #     print(x)
        #
        
        protcol=self.db['proteinAnnotations']
        ppicol=self.db['proteinInteraction']
        for d in os.listdir("."):
            if(os.path.isdir(d) and (not d.endswith("_data")) ):
                print("---> Feeding database | Current organism: ", d)
                ppis={}
                
                i=0
                f=open(d+'/data_uniprot_proteins.tsv',"r")
                for line in f:
                    if(i>0):
                        l=line.replace('\n','').split("\t")
                        if( not l[1] in prots):
                            prots.add(l[1])
                            obj = self.prepare_object(l)
                            x=protcol.insert_one(obj)
                            maporg[l[1]]=l[13]
                    i+=1
                f.close()
                
                i=0
                f=open(d+'/hpidb_data_uniprot_proteins.tsv',"r")
                for line in f:
                    if(i>0):
                        l=line.replace('\n','').split("\t")
                        if( not l[1] in prots):
                            prots.add(l[1])
                            obj = self.prepare_object(l)
                            x=protcol.insert_one(obj)
                            maporg[l[1]]=l[13]
                    i+=1
                f.close()
       
                f=open(d+'/uniprot_dataset_pos.tsv',"r")
                for line in f:
                    l=line.replace('\n','').split("\t")
                    if( not l[0] in ppis.keys()):
                        ppis[l[0]]=set()
                    if( not l[1] in ppis[l[0]] ):
                        ppis[l[0]].add(l[1])
                        
                    if( not l[1] in ppis.keys()):
                        ppis[l[1]]=set()
                    if( not l[0] in ppis[l[1]] ):
                        ppis[l[1]].add(l[0])
                f.close()
                
                f=open(d+'/hpidb_pos.tsv',"r")
                for line in f:
                    l=line.replace('\n','').split("\t")
                    if( not l[0] in ppis.keys()):
                        ppis[l[0]]=set()
                    if( not l[1] in ppis[l[0]] ):
                        ppis[l[0]].add(l[1])
                        
                    if( not l[1] in ppis.keys()):
                        ppis[l[1]]=set()
                    if( not l[0] in ppis[l[1]] ):
                        ppis[l[1]].add(l[0])
                f.close()
                
                for p1 in ppis.keys():
                    if(not p1 in prot_partners):
                        prot_partners.add(p1)
                        
                        partners=[]
                        for p2 in ppis[p1]:
                            if(p1 in maporg.keys() and p2 in maporg.keys()):
                                partners.append({ 'idp': p2, 'organism': maporg[p2] })
                        x=ppicol.insert_one({ 'protein': p1, 'partners': partners })
        

import sys
branch=sys.argv[1]
option=sys.argv[2]
if(branch=='prepare_data'):        
    a=Data_analysis()
    if(option=='1'):
        a.prepare_folders()
    if(option=='2'):
        a.prepare_list_to_mapping()
    if(option=='3'):
        a.execute_mapping()
    if(option=='4'):
        a.prepare_paramsInput_augmentation()
    if(option=='5'):
        a.remove_analysis_resFolders()
    if(option=='6'):
        a.prepare_input_augmentation()
    if(option=='7'):
        a.clean_not_needed_files()
        
if(branch=='feed_db'):        
    a=FeedDatabase()
    if(option=='1'):
        a.feed_protein_annotation()
