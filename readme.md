# Protein-Protein Explorer for Pathogens

This a simple web application implemented with Spring Java framework, that contains host-pathogen protein interaction data from pathogens in the database of Target-Pathogen Portal (http://target.sbg.qb.fcen.uba.ar/patho/) .
The pathogens' known PPIs were augmented using the methodology described in https://doi.org/10.1093/bioadv/vbad067 and its implemented workflow can be found in https://github.com/YasCoMa/hppidiscovery 
The application retrieves data from the mongodb database, that contains the protein interactions and the available functional annotations for the network proteins.

The augmented data for all genomes is ready to be fed into the mongodb, below are the steps to reconstruct the complete ppi db, so that when running the Java web app it is possible to explore the PPIs.

### Install MongoDB
Follow the steps described in https://www.digitalocean.com/community/tutorials/how-to-install-mongodb-on-ubuntu-20-04 . It worked for Ubuntu 2024 as well.
- Check if the db is up: `sudo systemctl status mongod`
- Put the db up: `sudo systemctl start mongod`

### Feed database with PPI data
The script feed\_genomes\_database/prepare\_for\_augmentation.py contains functions to create the data requirements to run the PPI augmentation.
The script feed\_genomes\_database/prepare\_db.py creates a user for the mongo database and feed the ppis and protein functional annotations into the mongodb. This script only needs pymongo as dependency. You must run this script inside the feed\_genomes\_database folder.
- Create db user: `python prepare_db.py 1`
- Feed PPIs data: `python prepare_db.py 2`

### Java Web application
If you did not change the username and password for the db user you do not have to alter anything. In case you did, change the db configuration in ppi\_spring\_app/src/main/resources/application.properties
Install the maven dependencies and in the visual studio editor, just go to Run >> Start Debugging
