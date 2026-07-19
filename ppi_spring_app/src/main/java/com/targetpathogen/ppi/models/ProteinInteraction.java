package com.targetpathogen.ppi.models;

import java.util.HashMap;
import java.util.ArrayList;

import org.springframework.data.annotation.Id;

public class ProteinInteraction {
    @Id
	private String id;
	private String protein;
	private ArrayList<HashMap<String, String>> partners = new ArrayList<HashMap<String, String>>();

	public ProteinInteraction(String protein, ArrayList<HashMap<String, String>> partners) {
        this.protein = protein;
        this.partners = partners;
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

	public ArrayList<HashMap<String, String>> getPartners() {
		return partners;
	}

	public void setPartners(ArrayList<HashMap<String, String>> partners) {
		this.partners = partners;
	}
}
