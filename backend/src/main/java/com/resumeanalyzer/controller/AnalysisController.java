package com.resumeanalyzer.controller;

import com.resumeanalyzer.dto.AnalysisRequest;
import com.resumeanalyzer.dto.AnalysisResponse;
import com.resumeanalyzer.service.AnalysisService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.responses.ApiResponses;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestPart;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import java.util.HashMap;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api")
@Tag(name = "Analysis", description = "Resume and Job Description Analysis APIs")
public class AnalysisController {

    private final AnalysisService analysisService;

    public AnalysisController(AnalysisService analysisService) {
        this.analysisService = analysisService;
    }

    @PostMapping(value = "/analyze", consumes = {"multipart/form-data"})
    @Operation(summary = "Analyze resume against job description",
            description = "Upload a resume file (PDF, DOCX, or TXT) and a job description to analyze the gap. " +
                    "Either resume file or resume text must be provided.")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "Analysis completed successfully",
                    content = @Content(mediaType = "application/json", schema = @Schema(implementation = AnalysisResponse.class))),
            @ApiResponse(responseCode = "400", description = "Invalid request parameters or unsupported file format"),
            @ApiResponse(responseCode = "413", description = "File size exceeds 10MB limit"),
            @ApiResponse(responseCode = "503", description = "NLP service unavailable")
    })
    public ResponseEntity<AnalysisResponse> analyzeResume(
            @RequestPart(value = "resume", required = false)
            MultipartFile resumeFile,
            @RequestParam(value = "resumeText", required = false)
            String resumeText,
            @RequestParam(value = "jobDescription", required = true)
            String jobDescription) {

        log.info("Received analysis request with file: {}, text provided: {}, jd length: {}",
                resumeFile != null ? resumeFile.getOriginalFilename() : "null",
                resumeText != null && !resumeText.isEmpty(),
                jobDescription.length());

        AnalysisResponse response = analysisService.analyzeWithFileOrText(resumeFile, resumeText, jobDescription);

        return ResponseEntity.ok(response);
    }

    @PostMapping("/analyze/text")
    @Operation(summary = "Analyze resume text against job description",
            description = "Analyze a resume provided as raw text and compare it against a job description.")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "Analysis completed successfully",
                    content = @Content(mediaType = "application/json", schema = @Schema(implementation = AnalysisResponse.class))),
            @ApiResponse(responseCode = "400", description = "Invalid request body or validation failed"),
            @ApiResponse(responseCode = "503", description = "NLP service unavailable")
    })
    public ResponseEntity<AnalysisResponse> analyzeResumeText(
            @Valid @RequestBody AnalysisRequest request) {

        log.info("Received text analysis request with resume length: {} and jd length: {}",
                request.getResumeText() != null ? request.getResumeText().length() : 0,
                request.getJobDescription().length());

        AnalysisResponse response = analysisService.analyzeWithText(request);

        return ResponseEntity.ok(response);
    }

    @GetMapping("/health")
    @Operation(summary = "Health check endpoint",
            description = "Returns the health status of the service and its dependencies.")
    @ApiResponses(value = {
            @ApiResponse(responseCode = "200", description = "Service is healthy")
    })
    public ResponseEntity<Map<String, String>> healthCheck() {
        Map<String, String> health = new HashMap<>();
        health.put("status", "UP");
        health.put("service", "resume-gap-analyzer");
        health.put("version", "1.0.0");

        log.debug("Health check called");
        return ResponseEntity.ok(health);
    }
}
