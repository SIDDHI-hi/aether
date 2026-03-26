using UnityEngine;

[RequireComponent(typeof(LineRenderer))]
public class WireSplineRenderer : MonoBehaviour
{
    public Transform startPoint;
    public Transform endPoint;
    public Color wireColor = Color.red;
    public int resolution = 20;

    void Start()
    {
        LineRenderer lr = GetComponent<LineRenderer>();
        lr.startWidth = 0.04f;
        lr.endWidth = 0.04f;
        lr.material.color = wireColor;
        lr.positionCount = resolution;

        DrawSpline(lr);
    }

    void DrawSpline(LineRenderer lr)
    {
        Vector3 p0 = startPoint.position;
        Vector3 p2 = endPoint.position;
        // Arc slightly upwards for visual clarity
        Vector3 p1 = (p0 + p2) / 2f + new Vector3(0, 0.5f, 0); 

        for (int i = 0; i < resolution; i++)
        {
            float t = i / (float)(resolution - 1);
            Vector3 point = CalculateQuadraticBezierPoint(t, p0, p1, p2);
            lr.SetPosition(i, point);
        }
    }

    Vector3 CalculateQuadraticBezierPoint(float t, Vector3 p0, Vector3 p1, Vector3 p2)
    {
        float u = 1 - t;
        float tt = t * t;
        float uu = u * u;
        Vector3 p = uu * p0; 
        p += 2 * u * t * p1; 
        p += tt * p2; 
        return p;
    }
}