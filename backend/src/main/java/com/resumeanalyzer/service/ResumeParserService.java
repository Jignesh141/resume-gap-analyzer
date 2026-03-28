package com.resumeanalyzer.service;

import com.resumeanalyzer.exception.ResumeParsingException;
import lombok.extern.slf4j.Slf4j;
import org.apache.pdfbox.Loader;
import org.apache.pdfbox.pdmodel.PDDocument;
import org.apache.pdfbox.text.PDFTextStripper;
import org.apache.poi.xwpf.usermodel.XWPFDocument;
import org.apache.poi.xwpf.usermodel.XWPFParagraph;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.charset.StandardCharsets;

@Slf4j
@Service
public class ResumeParserService {

    private static final String PDF_MIME_TYPE = "application/pdf";
    private static final String DOCX_MIME_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.document";
    private static final String TEXT_MIME_TYPE = "text/plain";

    public String parseResume(MultipartFile file) {
        if (file == null || file.isEmpty()) {
            throw new IllegalArgumentException("Resume file cannot be empty");
        }

        String contentType = file.getContentType();
        String filename = file.getOriginalFilename();

        log.debug("Parsing resume file: {} with content type: {}", filename, contentType);

        try {
            if (contentType != null && contentType.equals(PDF_MIME_TYPE)) {
                return parsePdfResume(file);
            } else if (contentType != null && contentType.equals(DOCX_MIME_TYPE)) {
                return parseDocxResume(file);
            } else if (contentType != null && contentType.equals(TEXT_MIME_TYPE)) {
                return parseTextResume(file);
            } else if (filename != null && filename.toLowerCase().endsWith(".pdf")) {
                return parsePdfResume(file);
            } else if (filename != null && filename.toLowerCase().endsWith(".docx")) {
                return parseDocxResume(file);
            } else if (filename != null && filename.toLowerCase().endsWith(".txt")) {
                return parseTextResume(file);
            } else {
                throw new ResumeParsingException(
                    "Unsupported file type. Only PDF, DOCX, and TXT files are supported.");
            }
        } catch (ResumeParsingException e) {
            throw e;
        } catch (Exception e) {
            log.error("Error parsing resume file: {}", filename, e);
            throw new ResumeParsingException("Failed to parse resume file: " + e.getMessage(), e);
        }
    }

    private String parsePdfResume(MultipartFile file) {
        try (PDDocument document = Loader.loadPDF(file.getBytes())) {
            PDFTextStripper stripper = new PDFTextStripper();
            String text = stripper.getText(document);
            log.debug("Successfully extracted text from PDF resume");
            return text;
        } catch (IOException e) {
            log.error("Error parsing PDF resume", e);
            throw new ResumeParsingException("Failed to parse PDF resume: " + e.getMessage(), e);
        }
    }

    private String parseDocxResume(MultipartFile file) {
        try (XWPFDocument document = new XWPFDocument(file.getInputStream())) {
            StringBuilder textBuilder = new StringBuilder();

            for (XWPFParagraph paragraph : document.getParagraphs()) {
                String paraText = paragraph.getText();
                if (paraText != null && !paraText.isEmpty()) {
                    textBuilder.append(paraText).append("\n");
                }
            }

            String text = textBuilder.toString();
            log.debug("Successfully extracted text from DOCX resume");
            return text;
        } catch (IOException e) {
            log.error("Error parsing DOCX resume", e);
            throw new ResumeParsingException("Failed to parse DOCX resume: " + e.getMessage(), e);
        }
    }

    private String parseTextResume(MultipartFile file) {
        try {
            byte[] fileContent = file.getBytes();
            String text = new String(fileContent, StandardCharsets.UTF_8);
            log.debug("Successfully extracted text from TXT resume");
            return text;
        } catch (IOException e) {
            log.error("Error parsing TXT resume", e);
            throw new ResumeParsingException("Failed to parse text resume: " + e.getMessage(), e);
        }
    }

    public void validateResumeText(String resumeText) {
        if (resumeText == null || resumeText.trim().isEmpty()) {
            throw new IllegalArgumentException("Resume text cannot be empty");
        }

        if (resumeText.trim().length() < 50) {
            throw new IllegalArgumentException("Resume text is too short. Minimum 50 characters required.");
        }
    }
}
