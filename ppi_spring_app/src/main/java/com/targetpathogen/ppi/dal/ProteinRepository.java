package com.targetpathogen.ppi.dal;

import com.targetpathogen.ppi.models.ProteinAnnotations;
import org.springframework.data.mongodb.repository.MongoRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface ProteinRepository extends MongoRepository<ProteinAnnotations, String> {
    
}