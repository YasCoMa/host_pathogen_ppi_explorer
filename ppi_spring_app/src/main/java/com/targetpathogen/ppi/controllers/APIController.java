package com.targetpathogen.ppi.controllers;

import java.io.IOException;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import org.bson.Document;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.http.MediaType;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestMethod;
import org.springframework.web.bind.annotation.RestController;

import com.mongodb.client.MongoClient;
import com.mongodb.client.MongoCollection;
import com.mongodb.client.MongoDatabase;
import com.mongodb.client.model.Filters;
import com.targetpathogen.ppi.models.ProteinAnnotations;

@RestController
public class APIController {
    @Autowired
	private MongoTemplate mongoTemplate;
    
    @Autowired
    private MongoClient mongoClient;

    @GetMapping("/api/get-organisms")
    public List<String> getOrganismProteins() {
        List<String> dat = new ArrayList<>();
        // Execute the find operation
        List<ProteinAnnotations> results = mongoTemplate.findAll(ProteinAnnotations.class);
        for (ProteinAnnotations protein : results) {
            String org = protein.getAnnotations().get("organism").get(0);
            if(!dat.contains(org)){
                dat.add(org);
            }
        }
        return dat;
    }

    @GetMapping("/api/get-protein-information/{proteinId}")
    public Map<String, ArrayList<String>> getProteinInformation(@PathVariable String proteinId) {
        List<String> dat = new ArrayList<>();
        // Execute the find operation
        Query query = new Query();
        query.addCriteria(Criteria.where("protein").is(proteinId));

        // Execute the find operation
        ProteinAnnotations results = mongoTemplate.findOne(query, ProteinAnnotations.class);
        Map<String, ArrayList<String>> proteinInfo = null;
        if (results != null) {
            proteinInfo = results.getAnnotations();
        }
        
        return proteinInfo;
    }

    @RequestMapping(
      value = "/api/get-proteins-by-organism",
      method = RequestMethod.POST,
      produces = "application/json; charset=utf-8",
      consumes = MediaType.APPLICATION_JSON_VALUE)
    public List<Map<String, Object>> getOrganismProteins(@RequestBody Map<String, Object> payload) {
        String organism = (String) payload.get("organism");

        List<Map<String, Object>> dat = new ArrayList<>();
        
        try {
            MongoDatabase database = mongoClient.getDatabase("tp_ppis");
            MongoCollection<Document> collection = database.getCollection("proteinAnnotations");
            for (Document doc : collection.find(Filters.eq("annotations.organism", organism) )) {
                HashMap<String, Object> proteinData = new HashMap<>();
                proteinData.put("id", doc.get("protein"));
                Document annotations = doc.get("annotations", Document.class);
                proteinData.put("name", String.join(",", annotations.get("protein_names", List.class)));
                dat.add(proteinData);
            }
        } catch (Exception e) {
            // TODO Auto-generated catch block
            e.printStackTrace();
        }
        
        // Define the query and column condition
        //Query query = new Query();
        //query.addCriteria(Criteria.where("organism").is(organism));

        // Execute the find operation
        //List<ProteinAnnotations> results = mongoTemplate.find(query, ProteinAnnotations.class);
        
        return dat;
    }
}