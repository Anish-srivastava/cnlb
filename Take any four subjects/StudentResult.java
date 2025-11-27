package com.example.demo.model;

import jakarta.persistence.*;

@Entity
@Table(name = "student_results")
public class StudentResult {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String studentName;

    private int sub1Insem, sub1Endsem;
    private int sub2Insem, sub2Endsem;
    private int sub3Insem, sub3Endsem;
    private int sub4Insem, sub4Endsem;
    private int sub5Insem, sub5Endsem;

    private int totalMarks;
    private double percentage;
    private double cgpa;

    // getters & setters
    // (same as PDF)
}
