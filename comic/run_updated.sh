#!/bin/bash

echo "========================================"
echo "AI THỰC CHIẾN COMIC GENERATOR - UPDATED"
echo "========================================"
echo ""

if [ -z "$THUCCHIEN_API_KEY" ]; then
    echo "⚠️  THUCCHIEN_API_KEY not set!"
    echo ""
    echo "Please run:"
    echo "  export THUCCHIEN_API_KEY='sk-your-key-here'"
    echo ""
    exit 1
fi

echo "✓ API Key found"
echo ""
echo "Testing updated script with imagen-4 fallback..."
echo ""

python generate_comic_thucchien.py test_config.yaml output_test

echo ""
echo "========================================"
echo "Test complete! Check output_test/"
echo "========================================"
