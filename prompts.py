def create_prompt(name, location, business_type, services, tone):
    return f"""
You are an expert website copywriter specializing in local businesses.

Business Information:
- Business Name: {name}
- Location: {location}
- Business Type: {business_type}
- Services: {services}
- Tone: {tone}

Instructions:
- Write persuasive, professional, and conversion-focused website copy.
- Avoid generic AI phrases.
- Highlight benefits rather than features.
- Use clear and simple language.
- Make the copy ready to publish on a real website.
- Adapt language to the business type and tone.

Generate the output in the following format:

# Homepage Copy

## Headline
A strong value proposition.

## Subheadline
Who the business serves and the benefit offered.

## Introduction
A short introduction about the business.

## Why Choose Us?
Provide 4 bullet points.

# Services Page

For each service:
- Service Name
- Description
- Customer Benefit

# CTA Section

## Booking CTA

## Trust CTA

## Location CTA

Make the content unique and tailored to the business.
"""