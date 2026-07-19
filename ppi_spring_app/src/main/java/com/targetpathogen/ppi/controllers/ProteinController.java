package com.targetpathogen.ppi.controllers;

import org.apache.commons.logging.Log;
import org.apache.commons.logging.LogFactory;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;

import com.targetpathogen.ppi.models.ProteinAnnotations;
import com.targetpathogen.ppi.models.ProteinInteraction;

import java.util.HashMap;
import java.util.ArrayList;

import com.mongodb.client.MongoClients;
import org.springframework.data.mongodb.core.MongoOperations;

@Controller
public class ProteinController {

    @Autowired
	private MongoTemplate mongoTemplate;

    private static final Log log = LogFactory.getLog(ProteinController.class);

    private String mount_network(ArrayList<HashMap<String, String>> arr, String source){
        String str="[ ";
        str+="{ \"data\": { \"id\": \""+source+"\" } },";
        for (int i = 0; i < arr.size(); i++) {
            String target=arr.get(i).get("idp");
            str+="{ \"data\": { \"id\": \""+target+"\" } },";

            String edgeid=source+target;
            str+="{ \"data\": { \"id\": \""+edgeid+"\", \"source\": \""+source+"\", \"target\": \""+target+"\" } } ";
            if(i!=arr.size()-1){
                str+=',';
            }
            
        }
        str+="] ";
        return str;
    }

	@GetMapping("/protein-information/{name}")
	public String proteinInformation(@PathVariable String name, Model model) {
        ProteinAnnotations prot = null;
        ProteinInteraction ppi = null;

        if(name!="all"){
            
            MongoOperations mongoOps = new MongoTemplate(MongoClients.create(), "tp_ppis");

            /*
            ArrayList<HashMap<String, String>> arr = new ArrayList<HashMap<String, String>> ();
            HashMap<String, String> testans = new HashMap<String, String>();
            testans.put("idp","Q21938");
            arr.add(testans);
            ProteinInteraction p = new ProteinInteraction("Q13435", arr);
            mongoOps.insert(p);

            p = mongoOps.findById(p.getId(), ProteinInteraction.class);
            log.info("Found: " + p);
            */
            
            /*
            HashMap<String, String> testans = new HashMap<String, String>();
            testans.put("ac","Q13435");
            testans.put("go_mf","go:19001");
            ProteinAnnotations p = new ProteinAnnotations("Q13435", testans);
            mongoOps.insert(p);

            p = mongoOps.findById(p.getId(), ProteinAnnotations.class);
            log.info("Found: " + p);*/

            //log.info(mongoOps.findAll(ProteinInteraction.class));

            Query query = new Query();
            query.addCriteria(Criteria.where("protein").is(name));
            prot = mongoTemplate.findOne(query, ProteinAnnotations.class);
            
            query = new Query();
            query.addCriteria(Criteria.where("protein").is(name));
            ppi = mongoTemplate.findOne(query, ProteinInteraction.class);
            log.info(ppi);
        }
        
        if(prot!=null && ppi!=null){
            ArrayList<HashMap<String, String>> partners = ppi.getPartners();
            model.addAttribute("id", prot.getProtein());
            model.addAttribute("name", String.join(", ", prot.getAnnotations().get("protein_names")) );
            model.addAttribute("organism", String.join(", ", prot.getAnnotations().get("organism")) );
            model.addAttribute("go_cc", String.join(", ", prot.getAnnotations().get("go_cc")) );
            model.addAttribute("go_mf", String.join(", ", prot.getAnnotations().get("go_mf")) );
            model.addAttribute("go_bp", String.join(", ", prot.getAnnotations().get("go_bp")) );
            model.addAttribute("length_ppis", partners.size() );

            String net = this.mount_network( partners, prot.getProtein());
            model.addAttribute("network", net );
        }
        else{
            model.addAttribute("id", name);
            model.addAttribute("name", "Unknown");
            model.addAttribute("organism", "Unknown");
            model.addAttribute("go_cc", "go00001");
            model.addAttribute("go_mf", "go00001");
            model.addAttribute("go_bp", "go00001");
            model.addAttribute("length_ppis", 0);

            String net = "[ { \"data\": { \"id\": \"a\" } }, { \"data\": { \"id\": \"b\" } }, { \"data\": { \"id\": \"ab\", \"source\": \"a\", \"target\": \"b\" } } ]";
            model.addAttribute("network", net );
        }
		return "proteinInformation"; // Name of the html template
	}

}