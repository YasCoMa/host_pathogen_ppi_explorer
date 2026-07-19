import os
import pymongo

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
    
    def create_user(self):
        # create user
        self.db.command( 'createUser', 'hpippi_user', pwd='hpippi_pass', roles=[{'role': 'readWrite', 'db': 'tp_ppis'}] )
        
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
option = int(sys.argv[1])

a = FeedDatabase()
if(option==1):
    a.create_user()
if(option==2):
    a.feed_protein_annotation()
