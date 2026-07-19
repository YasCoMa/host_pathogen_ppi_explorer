<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<!DOCTYPE HTML>
<html xmlns:th="http://www.thymeleaf.org">
    <head> 
        <title>Protein Information</title> 
        <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />

        <link rel="stylesheet" type="text/css" href="/webjars/bootstrap/dist/css/bootstrap.min.css" />
        <script src="/webjars/bootstrap/dist/js/bootstrap.min.js"></script>
        <script src="/webjars/cytoscape/dist/cytoscape.min.js"></script>
    </head>

    <body>
        <style>
            #net{
                width: 100%;
                height: 800px;
            }
        </style>

        <header>
            <h1>PPIs extension</h1>
            <nav class="nav nav-tabs">
                <a class="nav-link active" data-bs-toggle="tab" data-bs-target="#info" href="#">Protein Information</a>
                <a class="nav-link" data-bs-toggle="tab" data-bs-target="#ppinet" href="#">Network</a>
            </nav>
        </header>

        <main>
            <div class="tab-content">
                <div class="tab-pane fade show active" id="info" role="tabpanel">
                    <div class="container">
                        <div id="information">
                            <p th:text="'Protein: ' + ${id} + '!'" />
                            <p th:text="'GO-MF: ' + ${go_mf} + '!'" />
                            <p th:text="'GO-CC: ' + ${go_cc} + '!'" />
                        </div>
                    </div>
                </div>
                <div class="tab-pane fade" id="ppinet" role="tabpanel">
                    <div class="container">
                        <div id="net"> </div>

                        <script>
                            var cy = cytoscape({

                            container: document.getElementById('net'), // container to render in

                            elements: [ ${network} ],
                            /*elements: [ // list of graph elements to start with
                            { data: { id: 'a' } }, { data: { id: 'b' } }, { data: { id: 'ab', source: 'a', target: 'b' } }
                            ],*/

                            style: [ // the stylesheet for the graph
                            {
                                selector: 'node',
                                style: {
                                'background-color': '#666',
                                'label': 'data(id)'
                                }
                            },

                            {
                                selector: 'edge',
                                style: {
                                'width': 3,
                                'line-color': '#ccc',
                                'target-arrow-color': '#ccc',
                                'target-arrow-shape': 'triangle',
                                'curve-style': 'bezier'
                                }
                            }
                            ],

                            layout: {
                            name: 'grid',
                            rows: 1
                            }

                            });
                        </script>
                    </div>
                </div>
            </div>
        </main>
    </body>
</html>