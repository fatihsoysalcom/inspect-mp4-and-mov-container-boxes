import sys
import struct

def parse_boxes(data, offset=0, size=None):
    """
    Demonstrates how MP4/MOV files are just containers (boxes/atoms),
    not the raw video/audio format itself, as discussed in the article.
    """
    boxes = []
    end = offset + size if size else len(data)
    
    while offset < end:
        if offset + 8 > len(data):
            break
            
        # Read box size and type
        box_size, box_type = struct.unpack('>I4s', data[offset:offset+8])
        type_str = box_type.decode('latin1')
        
        # Handle large sizes (64-bit)
        header_size = 8
        if box_size == 1:
            if offset + 16 > len(data):
                break
            box_size = struct.unpack('>Q', data[offset+8:offset+16])[0]
            header_size = 16
        elif box_size == 0:
            box_size = len(data) - offset
            
        boxes.append((type_str, offset, box_size))
        offset += box_size
        
    return boxes

def create_dummy_mp4():
    """Creates a minimal valid MP4 container structure in memory."""
    # 'ftyp' box specifies file brand/compatibility
    ftyp_data = b'\x00\x00\x00\x20ftypisom\x00\x00\x02\x00isomiso2avc1mp41'
    # 'mdat' box holds the actual media streams (codecs)
    mdat_data = struct.pack('>I4s', 12, b'mdat') + b'\x00\x01\x02\x03'
    # 'moof' or 'moov' holds metadata describing codecs
    moov_data = struct.pack('>I4s', 8, b'moov')
    
    return ftyp_data + moov_data + mdat_data

if __name__ == '__main__':
    print("MOV/MP4 Container vs Codec Demonstration\n")
    
    # Generate a sample container structure
    sample_mp4 = create_dummy_mp4()
    
    print(f"Analyzing container of size {len(sample_mp4)} bytes...")
    print("Container Structure (Boxes/Atoms):")
    print("-" * 40)
    print(f"{'Box Type':<10} | {'Offset':<8} | {'Size':<8}")
    print("-" * 40)
    
    top_boxes = parse_boxes(sample_mp4)
    for b_type, b_offset, b_size in top_boxes:
        print(f"{b_type:<10} | {b_offset:<8} | {b_size:<8}")
        
    print("-" * 40)
    print("\nConclusion: The file extension (.mp4/.mov) only tells you")
    print("about this outer box structure, not the inner video/audio codecs!")
