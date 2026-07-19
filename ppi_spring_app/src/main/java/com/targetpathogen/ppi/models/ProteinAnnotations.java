package com.targetpathogen.ppi.models;

import java.util.HashMap;
import java.util.Map;
import java.util.ArrayList;

import org.springframework.data.annotation.Id;

public class ProteinAnnotations {
    @Id
    private String id;
	private String protein;
	private Map<String, ArrayList<String>> annotations = new HashMap<>();
    
    public ProteinAnnotations(String protein, Map<String, ArrayList<String>> annotations) {
        this.protein = protein;
        this.annotations = annotations;
    }

    public String getId() {
        return id;
    }
    
	public String getProtein() {
		return protein;
	}

	public void setProtein(String protein) {
		this.protein = protein;
	}

	public Map<String, ArrayList<String>> getAnnotations() {
		return annotations;
	}

	public void setUserSettings(Map<String, ArrayList<String>> annotation) {
		this.annotations = annotation;
	}
}
