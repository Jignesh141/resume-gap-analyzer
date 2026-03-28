package com.resumeanalyzer.controller;

import com.resumeanalyzer.dto.ActionItemDTO;
import com.resumeanalyzer.dto.AnalysisResponse;
import com.resumeanalyzer.dto.SkillGapDTO;
import com.resumeanalyzer.service.AnalysisService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.MockBean;
import org.springframework.http.MediaType;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.test.web.servlet.MockMvc;

import java.util.ArrayList;
import java.util.Arrays;

import static org.hamcrest.Matchers.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@WebMvcTest(AnalysisController.class)
class AnalysisControllerTests {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private AnalysisService analysisService;

    private AnalysisResponse createMockAnalysisResponse() {
        return AnalysisResponse.builder()
                .overallMatchScore(0.78)
                .skillGaps(Arrays.asList(
                        SkillGapDTO.builder()
                                .skillName("Kubernetes")
                                .gapType("missing")
                                .confidence(0.95)
                                .recommendation("Complete Kubernetes certification")
                                .build()
                ))
                .missingKeywords(Arrays.asList("containerization", "DevOps"))
                .semanticMatches(new ArrayList<>())
                .atsScore(0.82)
                .actionPlan(Arrays.asList(
                        ActionItemDTO.builder()
                                .priority("high")
                                .category("skills")
                                .action("Learn Kubernetes")
                                .details("Essential for this role")
                                .build()
                ))
                .resumeKeywords(Arrays.asList("Java", "Spring Boot", "AWS"))
                .jdKeywords(Arrays.asList("Java", "Kubernetes", "AWS", "Docker"))
                .build();
    }

    @Test
    void testHealthCheck() throws Exception {
        mockMvc.perform(get("/api/health"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.status", equalTo("UP")))
                .andExpect(jsonPath("$.service", equalTo("resume-gap-analyzer")));
    }

    @Test
    void testAnalyzeWithTextFile() throws Exception {
        AnalysisResponse mockResponse = createMockAnalysisResponse();
        when(analysisService.analyzeWithFileOrText(any(), any(), any()))
                .thenReturn(mockResponse);

        MockMultipartFile resumeFile = new MockMultipartFile(
                "resume",
                "resume.txt",
                "text/plain",
                "John Doe\nSoftware Engineer\nSkills: Java, Spring Boot".getBytes()
        );

        mockMvc.perform(multipart("/api/analyze")
                .file(resumeFile)
                .param("jobDescription", "Looking for a Java engineer with Spring Boot experience"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.overall_match_score", equalTo(0.78)))
                .andExpect(jsonPath("$.ats_score", equalTo(0.82)))
                .andExpect(jsonPath("$.skill_gaps", hasSize(1)))
                .andExpect(jsonPath("$.action_plan", hasSize(1)));
    }

    @Test
    void testAnalyzeWithText() throws Exception {
        AnalysisResponse mockResponse = createMockAnalysisResponse();
        when(analysisService.analyzeWithText(any()))
                .thenReturn(mockResponse);

        String requestBody = """
                {
                    "resumeText": "John Doe Software Engineer with Java experience",
                    "jobDescription": "Looking for a Java engineer with Spring Boot experience"
                }
                """;

        mockMvc.perform(post("/api/analyze/text")
                .contentType(MediaType.APPLICATION_JSON)
                .content(requestBody))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.overall_match_score", equalTo(0.78)))
                .andExpect(jsonPath("$.ats_score", equalTo(0.82)));
    }

    @Test
    void testAnalyzeWithMissingJobDescription() throws Exception {
        MockMultipartFile resumeFile = new MockMultipartFile(
                "resume",
                "resume.txt",
                "text/plain",
                "Sample resume content".getBytes()
        );

        mockMvc.perform(multipart("/api/analyze")
                .file(resumeFile))
                .andExpect(status().isBadRequest());
    }

    @Test
    void testAnalyzeWithEmptyJobDescription() throws Exception {
        String requestBody = """
                {
                    "resumeText": "Sample resume",
                    "jobDescription": ""
                }
                """;

        mockMvc.perform(post("/api/analyze/text")
                .contentType(MediaType.APPLICATION_JSON)
                .content(requestBody))
                .andExpect(status().isBadRequest());
    }
}
